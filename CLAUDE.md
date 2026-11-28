# ursova-social

Media pubblici dei post Instagram di Ursova.

- `calendar.json`: elenco dei post con data, tipo, stato, URL dei media e caption.
- `posts/<id>/`: caroselli `01.jpg…` (1080x1350) e Reel `reel.mp4` (1080x1920) con `cover.jpg`.
- `tools/render.py`: genera i media da `tools/content.py` (`python3 tools/render.py posts [filtro-id]`).
- `tools/build_calendar.py <sha>`: rigenera `calendar.json` e `README.md` con URL fissati al commit dei media.

Gli URL dei media puntano sempre a un commit preciso, mai a `main`.
