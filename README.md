# Video Streaming Worked Flow

Small programs that show what happens between "make me a five-second video" and the film on your screen: the size of the job, the noise that becomes a picture, the waiting, the queue, and the streaming. You run them on your own computer. You don't need a GPU, there is no web application, and the programs send nothing anywhere.

They accompany Part 23, "Worked Flow for Video Streaming," of the article series **Learning by Doing: AI Data Centers & AI Networking Infrastructure**. The code is the same as in Appendix D of the article. The programs for Part 22 are in [Image_Processing_Worked_Flow](https://github.com/Yonathan1963/Image_Processing_Worked_Flow).

<!-- Add the link to the article or the series here, for example your LinkedIn article URL. -->

![The eight steps of the flow, from the prompt to the stream](docs/worked-flow.png)

> **Read this before you use your own videos or voices**
>
> - Only use recordings that you made yourself or are allowed to edit, and only show and imitate people who agreed to it. [RESPONSIBLE_USE.md](RESPONSIBLE_USE.md) has the rules and the possible consequences.
> - You use everything here at your own risk. See [DISCLAIMER.md](DISCLAIMER.md).
> - Tools, video formats and AI models have their own licenses, and some cost money for business use. Checking and paying for them is up to you. See [THIRD_PARTY_LICENSES.md](THIRD_PARTY_LICENSES.md).

## What's inside

| Program | What it shows | Needs |
| --- | --- | --- |
| `videomath.py` | How much data is inside five seconds of video, and how quickly the work grows with length and resolution | Python only |
| `flipbook.py` | A diffusion model in about 30 lines, and why all frames have to be made together | Python only |
| `stream.sh` | A streaming service in miniature: a test film, three qualities, segments, and a label that disappears | FFmpeg and Bash |
| `watchwhile.py` | How long you have to wait before you can watch a film that isn't finished | Python only |
| `gang.py` | Eight GPUs for one clip, or one GPU for each of eight clips? | Python only |

**None of the programs makes an AI video, and none copies a face or a voice.** They calculate, or they use FFmpeg's test picture. So you can try everything without any recording of a real person.

## Install

You need [Python](https://www.python.org/downloads/) 3.11 or newer. There are no packages to install. Tested with Python 3.13 and FFmpeg 6.1 on Linux.

1. On this page, click **Code > Download ZIP** and unpack it. Or use Git:

   ```
   git clone https://github.com/Yonathan1963/Video_Streaming_Worked_Flow.git
   ```

2. Open a terminal in the unpacked folder. On Windows, write `py` instead of `python3` in the commands below.

3. Only for experiment 3, install [FFmpeg](https://ffmpeg.org/download.html):

   | System | Command |
   | --- | --- |
   | macOS with [Homebrew](https://brew.sh) | `brew install ffmpeg` |
   | Ubuntu or Debian | `sudo apt install ffmpeg` |
   | Windows | Install [WSL](https://learn.microsoft.com/windows/wsl/install), then use the Ubuntu command inside it |

## Run the experiments

### 1. What's inside five seconds?

```
python3 videomath.py
```

```
480p   5.06 s  raw    97 MB  latent (21, 60, 104)   32760 tokens   0.5 TB per GPU
720p   5.06 s  raw   224 MB  latent (21, 90, 160)   75600 tokens   1.1 TB per GPU
10 s  10.06 s  raw   445 MB  latent (41, 90, 160)  147600 tokens   2.1 TB per GPU
720p has 2.3 times the tokens, attention alone 5.3 times the work
measured by the authors: 3.2 times the time
```

The arithmetic uses the [published configuration](https://github.com/Wan-Video/Wan2.2/tree/main/wan/configs) of the open model Wan2.2. The last column, the traffic per GPU when eight of them share one clip, is an estimate and not a measurement.

**Try this:** add the line `clip("90 s", 1280, 720, 1441, 16)`. A minute and a half needs 1.3 million tokens. Now you know why nobody offers this as a single clip.

### 2. A diffusion model in about 30 lines

```
python3 flipbook.py
```

```
each frame alone:    green green red blue blue red red red
all frames together: red red red red red red red red
```

The world of this model consists of three pictures: completely red, completely green and completely blue. It starts with noise and asks in every step which of the three is hiding underneath. If each frame is denoised alone, every frame is perfect and the film flickers. If all frames share what they've seen, it's one film.

**Try this:** change `seed=4`. The first line changes wildly. The second one may pick another color, but always one for the entire film.

### 3. Your own little streaming service

The script writes about 44 MB into the current folder and **overwrites files with the same names**. So give it a folder of its own:

```
mkdir film
cd film
bash ../stream.sh
```

```
made with AI
#EXTM3U
#EXT-X-VERSION:3
#EXT-X-STREAM-INF:BANDWIDTH=5025900,RESOLUTION=1280x720,CODECS="avc1.64001f,mp4a.40.2"
q0.m3u8

#EXT-X-STREAM-INF:BANDWIDTH=2275900,RESOLUTION=960x540,CODECS="avc1.64001f,mp4a.40.2"
q1.m3u8

#EXT-X-STREAM-INF:BANDWIDTH=477400,RESOLUTION=640x360,CODECS="avc1.64001e,mp4a.40.2"
q2.m3u8

q0_0.ts 3802 kB
q1_0.ts 1722 kB
q2_0.ts 365 kB

(end of the note)
```

The sizes can differ a little on your computer. The first line is the note "made with AI" in the finished film `master.mp4`. (The film is only a test picture. The note is there so that it can get lost.) Before "(end of the note)," the script looks for the same note in the first segment, and there's nothing. Nobody removed it. It just didn't survive the conversion. So check the label in the file that reaches the viewer, not in the one in your storage.

To watch the film, stay in the folder `film` and start a small web server that only your own computer can reach:

```
python3 -m http.server --bind 127.0.0.1 8000
```

Then open `http://localhost:8000/index.m3u8` in Safari, or in [VLC](https://www.videolan.org/vlc/) under **Open Network Stream**. Stop the server with Ctrl+C.

### 4. When may I press play?

```
python3 watchwhile.py
```

```
live model, 17 fps for 16 fps  ratio   0.94   wait     0.9 s   with 5 s chunks     4.7 s
just too slow                  ratio   1.10   wait     7.0 s   with 5 s chunks    11.0 s
8 GPUs, large model            ratio  30.64   wait  1779.2 s   with 5 s chunks  1783.2 s
1 GPU, large model             ratio 205.73   wait 12284.7 s   with 5 s chunks 12288.7 s
```

The ratio says how many seconds of work are in one second of video. The film is 60 seconds long. Below 1, small chunks matter more than a faster accelerator. Above 1, you wait, and the longer the film, the longer you wait.

**Try this:** set the ratio of the second line to 1.0 and then to 1.01, and see where the comfortable world ends.

### 5. One after the other, or all at once?

```
python3 gang.py
```

```
 1 waiting, one clip on 8 GPUs    first   155 s   average   155 s   last   155 s
 1 waiting, two clips on 4 GPUs   first   289 s   average   289 s   last   289 s
 1 waiting, eight clips on 1 GPU  first  1042 s   average  1042 s   last  1042 s
 8 waiting, one clip on 8 GPUs    first   155 s   average   698 s   last  1241 s
 8 waiting, two clips on 4 GPUs   first   289 s   average   722 s   last  1155 s
 8 waiting, eight clips on 1 GPU  first  1042 s   average  1042 s   last  1042 s
24 waiting, one clip on 8 GPUs    first   155 s   average  1939 s   last  3722 s
24 waiting, two clips on 4 GPUs   first   289 s   average  1877 s   last  3464 s
24 waiting, eight clips on 1 GPU  first  1042 s   average  2083 s   last  3124 s
```

The times per clip come from the [table published by the makers of Wan2.2](https://github.com/Wan-Video/Wan2.2/blob/main/assets/comp_effic.png). The queue is calculated. With 8 clips waiting, the big group has the best average. With 24, the groups of four do, and the single GPUs are the first to finish everything. There's only a right setting for the current length of the queue.

### 6. The one that costs nothing

Agree on a word with your family that only you know. If somebody with a familiar voice ever calls and needs money at once, ask for the word.

## Contributing

This repository is published for reading and downloading. Changes by others aren't accepted here. You may work on your own copy under the terms of the license.

## License

The code in this repository: MIT, see [LICENSE](LICENSE). The license covers this code only, not the tools and models it refers to, and not the recordings you process with it.
