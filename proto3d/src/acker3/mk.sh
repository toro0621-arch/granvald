cp page.html web/index.html; t=$(cat web/acker.glb web/color.jpg web/orm.jpg | wc -c); sed -i "s/__TOTAL__/$t/;s/__GLB__/acker.glb/" web/index.html
