cp page.html web/index.html; t=$(cat web/grauwolf.glb web/color.jpg web/orm.jpg | wc -c); sed -i "s/__TOTAL__/$t/;s/__GLB__/grauwolf.glb/" web/index.html
