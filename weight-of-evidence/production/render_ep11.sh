#!/usr/bin/env bash
# Render the new 3D clips Case 11 uses (the motor glider, the two jets, the empty cabin, the radar scope,
# the desk with § 14 of the 2005 Aviation Security Act) and link the ones it reuses (the Scale, the
# courtroom, the TV, the shelf).
#   render_ep11.sh <prod_dir> [clip ...]     (no clips = all)
# Same recipe as render_ep01.sh: 960x540, every 2nd frame, Cycles CPU + denoise, ffmpeg
# upscales (Lanczos) and blends to 24 fps. Interrupted clips resume from their frames.
# The Higgsfield clips (ai_airfield_winter, ai_frankfurt_towers, ai_station_hall, ai_airport_dusk,
# ai_karlsruhe_court, ai_bundestag_dome, ai_stadium_night) are downloaded straight into <prod_dir>/anim.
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
            court_bench=ep07v2/court_bench court_witness=ep07v2/court_witness \
            tv_static=ep07v2/tv_static evidence_shelf=ep05/evidence_shelf; do
  c=${pair%%=*}; p=${pair#*=}; src=$PROD/../${p%%/*}/anim/${p#*/}.mp4
  if [ ! -e "$src" ]; then echo "not yet rendered: $p (for $c)"; continue; fi
  [ -e "$OUT/$c.mp4" ] || ln -sfn "$(cd "$(dirname "$src")" && pwd -P)/$(basename "$src")" "$OUT/$c.mp4"
done

# name | scene | last frame (24 fps) | samples | key=value ...
CLIPS=(
  "glider_far|glider|300|12|view=far"
  "glider_close|glider|240|12|view=close"
  "glider_alone|glider|240|12|view=alone"
  "jets_pair|jets|300|12|view=pair"
  "jets_close|jets|240|12|view=close"
  "jets_pass|jets|200|12|view=pass"
  "cabin_aisle|cabin|300|12|view=aisle push=0.3"
  "cabin_back|cabin|240|12|view=back push=0.3"
  "radar_push|radar|300|12|view=push push=0.3"
  "radar_face|radar|300|12|view=face push=0.3"
  "radar_room|radar|240|12|view=room push=0.3"
  "desk_luftsig14|desk|200|12|doc=luftsig14 view=push push=0.3"
  "desk_luftsig14_stack|desk|200|12|doc=luftsig14 view=stack push=0.3"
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
