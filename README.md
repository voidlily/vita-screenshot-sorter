# vita (ciel nosurge) screenshot sorter

made this for sorting screenshots from ciel nosurge after getting them off my
vita, because the vita sorts its screenshots in an annoying way by default

only tested on linux, should work fine on mac, windows i have no clue

no ai <3

## help

Vita screenshots have a very "interesting" naming scheme

```text
ux0:/picture/SCREENSHOT/gf/Ciel nosurge_3.png
```

Screenshots get hashed(?) somehow and put into a 2 letter folder based on
whatever the hash result is (assuming it's even a hash).

If there are multiple screenshots from the same game in the same "hash"
folder, append numbers to the end to resolve collisions.

## usage

pull `ux0:/picture/SCREENSHOT` off your vita using vitashell

i like to put the SCREENSHOT folder in the project root, so `SCREENSHOT/` is the
default

``` sh
uv run screenshots
```

for a different place

``` sh
uv run screenshots --input-dir /path/to/SCREENSHOT
```

sorted screenshots end up in the `out/` folder

before

(yes, mtimes from the vita are naive timestamps in utc)

``` sh
.rw-r--r-- 763k lily 14 Dec 16:41 /tmp/SCREENSHOT/gf/'Ciel nosurge_3.png'
```

after

``` sh
.rw-r--r-- 763k lily 14 Dec 16:41  '2026-12-14T16:41:00+00:00-gf-Ciel nosurge_3.png'
```

note: the mtime on vita seems to have minute resolution so to further avoid
collisions, it keeps in the folder and filename

this means if you take screenshots in rapid succession they may be out of order
when sorted but it's the best i could manage
