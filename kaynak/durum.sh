# kullanim: durum.sh dosya.json  -> herkese acik sitedeki ilerleme (yalniz kisa baslik, istegin tam metni degil)
set -e;d=$(mktemp -d);cp "$1" $d/durum.json;cd $d;git init -q -b durum;git config user.name must3y;git config user.email must3y@users.noreply.github.com;git add .;git commit -qm durum;git push -qf https://github.com/must3y/range-masasi.git durum
