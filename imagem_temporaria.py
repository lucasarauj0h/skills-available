"""Transfere PNG/JPEG por HTTPS para copiar ou compartilhar no celular.

Modo automático: instale flask, waitress, ngrok e qrcode no ambiente Python.
Com NGROK_AUTHTOKEN configurado, execute:
python imagem_temporaria.py grafico.png --local

Hospedagem: instale Flask e gunicorn, configure IMAGEM_CHAVE como segredo e
inicie com: gunicorn --workers 1 --threads 4 --bind "0.0.0.0:${PORT:-8000}" imagem_temporaria:app
Use uma única instância. O serviço mantém as imagens apenas em memória.

Computador: configure IMAGEM_CHAVE com o mesmo valor e execute:
python imagem_temporaria.py grafico.png https://seu-servico
Para exibir um QR no terminal, instale o pacote Python qrcode e acrescente --qr.
"""

import argparse
from dataclasses import dataclass
import json
import math
import os
from pathlib import Path
import re
import secrets
import sys
from threading import Event, Lock, Thread, Timer
from time import monotonic
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit
from urllib.request import Request, urlopen


ANTES_DE_ABRIR = 300
DEPOIS_DE_ABRIR = 30
LIMITE_BYTES = 5 * 1024 * 1024
LIMITE_IMAGENS = 16
ASSINATURAS = {
    "image/png": b"\x89PNG\r\n\x1a\n",
    "image/jpeg": b"\xff\xd8\xff",
}

PAGINA = """<!doctype html>
<html lang="pt-BR">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Imagem temporária</title>
<style>
body{margin:0;background:#f4f5f7;color:#162131;font:16px system-ui,sans-serif}
main{max-width:640px;margin:32px auto;padding:0 18px}
img{display:block;max-width:100%;max-height:64vh;margin:20px auto;background:white}
[hidden]{display:none!important}
button,a{font:inherit;display:inline-block;padding:12px 16px;margin:0 6px 8px 0;
border:1px solid #153a32;border-radius:8px;background:white;color:#153a32;text-decoration:none}
button:disabled{opacity:.45}
#compartilhar{background:#153a32;color:white}
</style>
<main>
<h1>Imagem temporária</h1>
<p id="estado" role="status">Carregando imagem…</p>
<img id="imagem" alt="Imagem recebida" hidden>
<div id="acoes" hidden>
<button id="compartilhar" type="button" hidden>Compartilhar imagem</button>
<button id="copiar" type="button" hidden disabled>Copiar imagem</button>
<a id="baixar">Baixar imagem</a>
</div>
<p id="retorno" role="status"></p>
</main>
<script>
const estado = document.querySelector('#estado');
const imagem = document.querySelector('#imagem');
const acoes = document.querySelector('#acoes');
const compartilhar = document.querySelector('#compartilhar');
const copiar = document.querySelector('#copiar');
const baixar = document.querySelector('#baixar');
const retorno = document.querySelector('#retorno');

async function abrir() {
  const token = location.hash.slice(1);
  if (!/^[A-Za-z0-9_-]{24}$/.test(token)) {
    estado.textContent = 'Link incompleto.';
    return;
  }

  try {
    const resposta = await fetch('/retirar', {
      method: 'POST', body: token, cache: 'no-store',
      headers: {'ngrok-skip-browser-warning': 'true'}
    });
    if (resposta.status === 410) {
      estado.textContent = 'Este link expirou. Gere outro no computador.';
      return;
    }
    if (!resposta.ok) throw new Error();
    const prazo = performance.now() + Number(resposta.headers.get('X-Tempo-Restante-Ms'));
    const imagemRecebida = await resposta.blob();
    const png = imagemRecebida.type === 'image/png';
    const nome = png ? 'imagem.png' : 'imagem.jpg';
    const arquivo = new File([imagemRecebida], nome, {type: imagemRecebida.type});
    const url = URL.createObjectURL(arquivo);
    imagem.src = url;
    imagem.hidden = false;
    baixar.href = url;
    baixar.download = nome;
    acoes.hidden = false;

    let blobParaCopiar = png ? imagemRecebida : null;
    compartilhar.hidden = !navigator.canShare?.({files: [arquivo]});
    copiar.hidden = !(navigator.clipboard?.write && window.ClipboardItem);
    copiar.disabled = !blobParaCopiar;

    const atualizar = () => {
      const segundos = Math.ceil((prazo - performance.now()) / 1000);
      if (segundos > 0) {
        estado.textContent = 'Link expira em ' + segundos + ' s.';
        return;
      }
      estado.textContent = 'Este link expirou.';
      imagem.hidden = true;
      imagem.removeAttribute('src');
      acoes.hidden = true;
      URL.revokeObjectURL(url);
      clearInterval(relogio);
      document.removeEventListener('visibilitychange', atualizar);
    };
    const relogio = setInterval(atualizar, 200);
    document.addEventListener('visibilitychange', atualizar);
    atualizar();

    compartilhar.onclick = async () => {
      if (performance.now() >= prazo) return atualizar();
      try {
        await navigator.share({files: [arquivo]});
      } catch (erro) {
        if (erro.name !== 'AbortError') retorno.textContent = 'Compartilhamento indisponível. Tente baixar.';
      }
    };
    copiar.onclick = async () => {
      if (performance.now() >= prazo) return atualizar();
      try {
        await navigator.clipboard.write([new ClipboardItem({'image/png': blobParaCopiar})]);
        retorno.textContent = 'Imagem copiada.';
      } catch {
        retorno.textContent = 'Não foi possível copiar. Tente compartilhar ou baixar.';
      }
    };
    if (!png && !copiar.hidden) {
      try {
        await imagem.decode();
        const tela = document.createElement('canvas');
        tela.width = imagem.naturalWidth;
        tela.height = imagem.naturalHeight;
        tela.getContext('2d').drawImage(imagem, 0, 0);
        tela.toBlob(blob => {
          blobParaCopiar = blob;
          copiar.disabled = !blob;
        }, 'image/png');
      } catch {
        copiar.hidden = true;
      }
    }
  } catch {
    estado.textContent = 'Não foi possível abrir a imagem.';
  }
}
abrir();
</script>
</html>"""


@dataclass
class Imagem:
    dados: bytes
    tipo: str
    expira: float
    timer: Timer
    aberta: bool = False


def criar_app(chave_upload=None, ao_expirar=None):
    from flask import Flask, Response, abort, jsonify, request

    aplicacao = Flask(__name__)
    aplicacao.config["MAX_CONTENT_LENGTH"] = LIMITE_BYTES
    imagens = {}
    trava = Lock()

    def agendar_expiracao(token, expira):
        def apagar():
            with trava:
                atual = imagens.get(token)
                if not atual or atual.expira != expira:
                    return
                del imagens[token]
            if ao_expirar is not None:
                ao_expirar()

        timer = Timer(max(0, expira - monotonic()), apagar)
        timer.daemon = True
        timer.start()
        return timer

    @aplicacao.after_request
    def definir_cabecalhos(resposta):
        resposta.headers["Cache-Control"] = "no-store, max-age=0"
        resposta.headers["Referrer-Policy"] = "no-referrer"
        resposta.headers["X-Content-Type-Options"] = "nosniff"
        resposta.headers["X-Frame-Options"] = "DENY"
        resposta.headers["Content-Security-Policy"] = (
            "default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; "
            "img-src blob:; connect-src 'self'; frame-ancestors 'none'; base-uri 'none'"
        )
        return resposta

    @aplicacao.get("/")
    def pagina():
        return Response(PAGINA, mimetype="text/html")

    @aplicacao.post("/enviar")
    def enviar():
        chave = chave_upload if chave_upload is not None else os.environ.get("IMAGEM_CHAVE", "")
        esperado = f"Bearer {chave}".encode()
        recebido = request.headers.get("Authorization", "").encode()
        if not chave or not secrets.compare_digest(esperado, recebido):
            abort(401)
        tipo = request.mimetype
        if tipo not in ASSINATURAS:
            abort(415)
        dados = request.get_data()
        if not dados.startswith(ASSINATURAS[tipo]):
            abort(415)
        with trava:
            if len(imagens) >= LIMITE_IMAGENS:
                abort(429)
            token = secrets.token_urlsafe(18)
            expira = monotonic() + ANTES_DE_ABRIR
            imagens[token] = Imagem(dados, tipo, expira, agendar_expiracao(token, expira))
        return jsonify(token=token), 201

    @aplicacao.post("/retirar")
    def retirar():
        if request.content_length != 24:
            abort(410)
        token = request.get_data(as_text=True)
        if not re.fullmatch(r"[A-Za-z0-9_-]{24}", token):
            abort(410)
        with trava:
            agora = monotonic()
            imagem = imagens.get(token)
            if imagem is None or imagem.expira <= agora:
                abort(410)
            if not imagem.aberta:
                imagem.timer.cancel()
                imagem.aberta = True
                imagem.expira = agora + DEPOIS_DE_ABRIR
                imagem.timer = agendar_expiracao(token, imagem.expira)
            restante = math.floor((imagem.expira - agora) * 1000)
            resposta = Response(imagem.dados, mimetype=imagem.tipo)
            resposta.headers["X-Tempo-Restante-Ms"] = str(restante)
        return resposta

    return aplicacao


def publicar_imagem(caminho, origem, chave):
    destino = urlsplit(origem)
    teste_local = destino.scheme == "http" and destino.hostname in {"localhost", "127.0.0.1"}
    if (not destino.hostname or destino.username or destino.password or destino.query
            or destino.fragment or destino.path.strip("/") or (destino.scheme != "https" and not teste_local)):
        raise ValueError("Informe a origem HTTPS do serviço, sem caminho ou parâmetros.")
    if not chave:
        raise ValueError("Configure a variável de ambiente IMAGEM_CHAVE.")
    with caminho.open("rb") as arquivo:
        dados = arquivo.read(LIMITE_BYTES + 1)
    if len(dados) > LIMITE_BYTES:
        raise ValueError("Use uma imagem de até 5 MiB.")
    tipo = next((mime for mime, assinatura in ASSINATURAS.items() if dados.startswith(assinatura)), None)
    if tipo is None:
        raise ValueError("Use uma imagem PNG ou JPEG.")

    base = origem.rstrip("/")
    pedido = Request(
        f"{base}/enviar",
        data=dados,
        headers={"Authorization": f"Bearer {chave}", "Content-Type": tipo},
        method="POST",
    )
    with urlopen(pedido, timeout=20) as resposta:
        token = json.load(resposta)["token"]
    return f"{base}/#{token}"


def mostrar_link(url, qr):
    print(url, flush=True)
    if not qr:
        return
    try:
        import qrcode
    except ImportError:
        print("Para exibir o QR, instale o pacote qrcode no ambiente Python.", file=sys.stderr)
        return
    codigo = qrcode.QRCode()
    codigo.add_data(url)
    codigo.print_ascii(tty=False, invert=True)
    sys.stdout.flush()


def compartilhar_localmente(caminho, qr=True):
    """Abre um túnel HTTPS, lê a imagem local e encerra o serviço quando o link expira."""
    try:
        import ngrok
        from waitress import create_server
    except ImportError as erro:
        raise RuntimeError("Instale as dependências do modo local: flask, waitress e ngrok.") from erro

    if not os.environ.get("NGROK_AUTHTOKEN", "").strip():
        raise ValueError("Configure NGROK_AUTHTOKEN com o token da sua conta do ngrok.")
    dominio = os.environ.get("NGROK_DOMAIN", "").strip()
    opcoes_tunel = {"domain": dominio} if dominio else {}
    chave = secrets.token_urlsafe(32)
    expirou = Event()
    servidor = create_server(
        criar_app(chave_upload=chave, ao_expirar=expirou.set),
        host="127.0.0.1",
        port=0,
        max_request_body_size=LIMITE_BYTES,
    )
    thread = Thread(target=servidor.run, daemon=True)
    thread.start()
    local = f"127.0.0.1:{servidor.effective_port}"
    try:
        try:
            tunel = ngrok.forward(local, authtoken_from_env=True, **opcoes_tunel)
        except (ValueError, RuntimeError, OSError) as erro:
            raise RuntimeError(f"Não foi possível iniciar o túnel ngrok. {erro}") from erro
        origem = tunel.url().rstrip("/")
        try:
            link_local = publicar_imagem(Path(caminho), f"http://{local}", chave)
            mostrar_link(f"{origem}/#{urlsplit(link_local).fragment}", qr)
            print("Aguardando abertura ou expiração. Ctrl+C encerra o link.", flush=True)
            expirou.wait(ANTES_DE_ABRIR + DEPOIS_DE_ABRIR + 1)
        finally:
            ngrok.disconnect(origem)
    finally:
        servidor.close()
        servidor.task_dispatcher.shutdown()
        thread.join(timeout=2)


def main():
    parser = argparse.ArgumentParser(description="Gera um link temporário para uma imagem.")
    parser.add_argument("imagem", type=Path)
    parser.add_argument("origem", nargs="?", help="URL HTTPS de um serviço já hospedado")
    parser.add_argument("--local", action="store_true", help="Inicia o servidor e o túnel ngrok, com QR")
    parser.add_argument("--qr", action="store_true", help="Exibe o QR no terminal se qrcode estiver instalado")
    args = parser.parse_args()
    if bool(args.origem) == args.local:
        parser.error("Informe a URL do serviço ou use --local.")

    try:
        if args.local:
            compartilhar_localmente(args.imagem)
        else:
            url = publicar_imagem(args.imagem, args.origem, os.environ.get("IMAGEM_CHAVE", ""))
            mostrar_link(url, args.qr)
    except KeyboardInterrupt:
        print("\nEnvio encerrado.")
    except HTTPError as erro:
        parser.exit(1, f"O servidor recusou o envio (HTTP {erro.code}).\n")
    except (URLError, OSError, RuntimeError, ValueError, KeyError) as erro:
        parser.exit(1, f"Falha no envio. {erro}\n")


if __name__ == "__main__":
    main()
else:
    app = criar_app()
