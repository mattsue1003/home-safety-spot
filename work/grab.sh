#!/bin/zsh
# grab.sh name... : move Gemini downloads from the last 10 min (oldest first) to raw/name.jpg + a small preview
cd "${0:A:h}"
fs=("${(@f)$(find ~/Downloads -maxdepth 1 -name 'Gemini_Generated_Image*' -mmin -10 -type f -print0 | xargs -0 ls -tr 2>/dev/null)}")
i=1
for n in "$@"; do f="$fs[$i]"; [ -z "$f" ] && { echo "NO FILE for $n"; exit 1; }
mv "$f" raw/$n.jpg && python3 -c "
from PIL import Image;import sys
im=Image.open('raw/$n.jpg').convert('RGB');print('$n',im.size);im.resize((1376,int(1376*im.height/im.width))).save('raw/$n.pv.jpg',quality=85)"; ((i++)); done
