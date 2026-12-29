python3 mkpage.py && cp page.html web/index.html; t=$(cat web/esta.glb web/color.jpg web/orm.jpg | wc -c); sed -i "s/__TOTAL__/$t/;s/__GLB__/esta.glb/" web/index.html
