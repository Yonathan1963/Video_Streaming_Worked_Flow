# 30 seconds of test picture and a tone, with a note that says where it comes from
ffmpeg -v error -y -f lavfi -i testsrc2=size=1280x720:rate=24:duration=30 -f lavfi \
  -i sine=frequency=440:duration=30 -c:v libx264 -b:v 4500k -maxrate 4500k -bufsize 9000k \
  -g 48 -pix_fmt yuv420p -c:a aac -metadata comment="made with AI" master.mp4
ffprobe -v error -show_entries format_tags=comment -of csv=p=0 master.mp4

# three qualities, cut into pieces of 6 seconds
ffmpeg -v error -y -i master.mp4 -filter_complex \
  "[0:v]split=3[a][b][c];[b]scale=960:540[b2];[c]scale=640:360[c2]" \
  -map "[a]" -map 0:a -map "[b2]" -map 0:a -map "[c2]" -map 0:a -c:v libx264 -c:a aac \
  -g 48 -keyint_min 48 -sc_threshold 0 -b:v:0 4500k -b:v:1 2000k -b:v:2 365k \
  -maxrate:v:0 4500k -maxrate:v:1 2000k -maxrate:v:2 365k \
  -bufsize:v:0 9000k -bufsize:v:1 4000k -bufsize:v:2 730k \
  -f hls -hls_time 6 -hls_playlist_type vod -master_pl_name index.m3u8 \
  -var_stream_map "v:0,a:0 v:1,a:1 v:2,a:2" -hls_segment_filename "q%v_%d.ts" q%v.m3u8
cat index.m3u8
ls -l q*_0.ts | awk '{printf "%s %.0f kB\n", $NF, $5 / 1000}'
ffprobe -v error -show_entries format_tags=comment -of csv=p=0 q0_0.ts
echo "(end of the note)"
