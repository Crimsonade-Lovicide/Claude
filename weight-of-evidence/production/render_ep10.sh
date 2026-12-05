#!/usr/bin/env bash
# Render the new 3D clips Case 10 uses (the empty consulting room, the desk with the 1976 opinion, the
# complaint as the opinion quotes it, Civ. Code § 43.92 and 45 C.F.R. § 164.512(j)) and link the ones it
# reuses (the Scale, the courtroom, the TV, the blank page, the rain window, the shelf, the corridor, the
# book, the care-home window).
#   render_ep10.sh <prod_dir> [clip ...]     (no clips = all)
# Same recipe as render_ep01.sh: 960x540, every 2nd frame, Cycles CPU + denoise, ffmpeg
# upscales (Lanczos) and blends to 24 fps. Interrupted clips resume from their frames.
# The Higgsfield clips (ai_campus_night, ai_dance_hall, ai_bay_dusk, ai_hospital_1969, ai_police_car_1969,
# ai_ca_court, ai_va_hospital, ai_london_courts) are downloaded straight into <prod_dir>/anim.
set -euo pipefail
PROD=${1:?prod dir}; shift || true
PY=${WOE_PY:-python}
HERE=$(cd "$(dirname "$0")" && pwd)
OUT=$PROD/anim
mkdir -p "$OUT"
# clips reused from earlier cases (name in this case = case/clip). The script's "tv" is tv_static; the
# corridor is Case 01's, linked as corridor_b as in Case 07. A source that isn't rendered yet is skipped
# (run this again once it is); a dangling link from an earlier run is replaced.
for pair in scale_empty=ep01/scale_empty scale_tip_left=ep01/scale_tip_left \
            scale_tip_right=ep01/scale_tip_right scale_level_loaded=ep01/scale_level_loaded \
            court_push=ep07v2/court_push court_bench=ep07v2/court_bench \
            court_witness=ep07v2/court_witness court_gallery=ep07v2/court_gallery \
            tv_static=ep07v2/tv_static desk_blank_pen=ep07v2/desk_blank_pen \
            ward_window=ep07v2/ward_window ai_rain_window=ep07v2/ai_rain_window \
            evidence_shelf=ep05/evidence_shelf corridor_b=ep01/corridor book_night=ep04/book_night; do
  c=${pair%%=*}; p=${pair#*=}; src=$PROD/../${p%%/*}/anim/${p#*/}.mp4
  if [ ! -e "$src" ]; then echo "not yet rendered: $p (for $c)"; continue; fi
  [ -e "$OUT/$c.mp4" ] || ln -sfn "$(cd "$(dirname "$src")" && pwd -P)/$(basename "$src")" "$OUT/$c.mp4"
done

# name | scene | last frame (24 fps) | samples | key=value ...
CLIPS=(
  "consult_push|consult|300|12|view=push"
  "consult_wide|consult|300|12|view=wide"
  "consult_chair|consult|240|12|view=chair"
  "desk_t76|desk|200|12|doc=t76 view=push push=0.3"
  "desk_t76_pen|desk|200|14|doc=t76 view=pen push=0.3"
  "desk_t76_stack|desk|200|12|doc=t76 view=stack push=0.3"
  "desk_t76_complaint|desk|160|12|doc=t76_complaint view=push push=0.3"
  "desk_civ4392|desk|200|12|doc=civ4392 view=push push=0.3"
  "desk_hipaa|desk|200|12|doc=hipaa view=push push=0.3"
)

want() { [ $# -eq 0 ] && return 0; for w in "${@:2}"; do [ "$w" = "$1" ] && return 0; done; return 1; }

for spec in "${CLIPS[@]}"; do
  IFS='|' read -r name scene last samples kv <<<"$spec"
  if [ $# -gt 0 ] && ! want "$name" "$@"; then continue; fi
  dir=$OUT/$name
  if [ -f "$OUT/$name.mp4" ]; then echo "skip $name"; continue; fi
  mkdir -p "$dir"
  echo "render $name ($scene 0..$last step 2, $samples spp)"
  # shellcheck disable=SC2086
  nice -n 5 "$PY" "$HERE/scenes.py" "$scene" "$dir" --frames "0:$last" --step 2 \
      --res 960x540 --samples "$samples" name="$name" $kv >"$dir.log" 2>&1
  ffmpeg -y -loglevel error -framerate 12 -pattern_type glob -i "$dir/${name}_*.png" \
      -vf "scale=1920:1080:flags=lanczos,framerate=fps=24" \
      -c:v libx264 -preset slow -crf 16 -pix_fmt yuv420p "$OUT/$name.mp4"
  echo "done $name"
done
