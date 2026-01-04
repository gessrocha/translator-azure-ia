import os
import sys
import argparse
import requests
from typing import List

"""
Tradutor de artigos simples usando Microsoft Translator (Azure Cognitive Services Translator)

Requisitos: exportar as variáveis de ambiente:
- TRANSLATOR_KEY: chave da subscription
- TRANSLATOR_ENDPOINT: endpoint, ex: https://api.cognitive.microsofttranslator.com
- TRANSLATOR_REGION: região do recurso, pode não ser necessária para alguns tipos de recurso

Uso:
python tradutor.py --input artigo.txt --output artigo_pt.txt --to pt
"""


def chunk_text(text: str, max_chars: int = 4000) -> List[str]:
	parts = []
	current = []
	cur_len = 0
	for para in text.split("\n\n"):
		if not para.strip():
			current.append(para)
			continue
		part_len = len(para)
		if cur_len + part_len + 2 > max_chars and current:
			parts.append("\n\n".join(current))
			current = [para]
			cur_len = part_len
		else:
			current.append(para)
			cur_len += part_len + 2
	if current:
		parts.append("\n\n".join(current))
	return parts


def translate_chunks(chunks: List[str], to_lang: str) -> str:
	key = os.getenv("TRANSLATOR_KEY")
	endpoint = os.getenv("TRANSLATOR_ENDPOINT", "https://api.cognitive.microsofttranslator.com")
	region = os.getenv("TRANSLATOR_REGION")
	if not key:
		raise RuntimeError("TRANSLATOR_KEY não definida")

	path = "/translate?api-version=3.0&to={}".format(to_lang)
	url = endpoint.rstrip("/") + path

	headers = {
		"Ocp-Apim-Subscription-Key": key,
		"Content-Type": "application/json",
	}
	if region:
		headers["Ocp-Apim-Subscription-Region"] = region

	translated_parts = []
	for i in range(0, len(chunks)):
		body = [{"Text": chunks[i]}]
		resp = requests.post(url, headers=headers, json=body)
		if resp.status_code != 200:
			raise RuntimeError(f"Erro na API de tradução: {resp.status_code} {resp.text}")
		data = resp.json()
		# data é uma lista; cada item contém 'translations' com lista de traduções
		translated = "".join([t["translations"][0]["text"] if isinstance(t, dict) else '' for t in data])
		# API normalmente retorna list with one element; we take the first translation
		if not translated and isinstance(data, list) and data and "translations" in data[0]:
			translated = data[0]["translations"][0]["text"]
		translated_parts.append(translated)

	return "\n\n".join(translated_parts)


def translate_text(text: str, to_lang: str = "pt") -> str:
	chunks = chunk_text(text)
	return translate_chunks(chunks, to_lang)


def main(argv=None):
	parser = argparse.ArgumentParser(description="Traduz artigos usando Microsoft Translator")
	parser.add_argument("--input", "-i", required=False, help="Arquivo de entrada (ou '-' para stdin)")
	parser.add_argument("--output", "-o", required=False, help="Arquivo de saída (padrão: stdout)")
	parser.add_argument("--to", "-t", default="pt", help="Idioma alvo (ex: pt, en, esp)")
	args = parser.parse_args(argv)

	if args.input and args.input != "-":
		with open(args.input, "r", encoding="utf-8") as f:
			text = f.read()
	else:
		text = sys.stdin.read()

	result = translate_text(text, args.to)

	if args.output:
		with open(args.output, "w", encoding="utf-8") as f:
			f.write(result)
	else:
		sys.stdout.write(result)


if __name__ == "__main__":
	main()

