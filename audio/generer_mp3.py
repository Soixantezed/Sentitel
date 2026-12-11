"""Génère les MP3 (voix neuronale Microsoft zh-CN-XiaoxiaoNeural) des textes chinois donnés.

Usage : python3 audio/generer_mp3.py "你好" "谢谢。" ...
Nom de fichier : audio/mp3/<10 premiers caractères du sha1 du texte>.mp3 (même règle que les pages).
Dépendance : pip install edge-tts ; réseau : speech.platform.bing.com doit être autorisé.
"""
import asyncio, hashlib, os, sys
import edge_tts

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "mp3")
VOIX, DEBIT = "zh-CN-XiaoxiaoNeural", "-10%"

def nom(texte):
    return hashlib.sha1(texte.encode()).hexdigest()[:10] + ".mp3"

async def un(texte, sem):
    chemin = os.path.join(OUT, nom(texte))
    if os.path.exists(chemin) and os.path.getsize(chemin) > 1000:
        return
    async with sem:
        for essai in range(4):
            try:
                await edge_tts.Communicate(texte, VOIX, rate=DEBIT, proxy=os.environ.get("HTTPS_PROXY")).save(chemin)
                print("ok", texte, nom(texte)); return
            except Exception:
                await asyncio.sleep(2 * (essai + 1))
        print("ÉCHEC", texte)

async def main(textes):
    os.makedirs(OUT, exist_ok=True)
    sem = asyncio.Semaphore(4)
    await asyncio.gather(*(un(t, sem) for t in textes))

if __name__ == "__main__":
    asyncio.run(main(sys.argv[1:]))
