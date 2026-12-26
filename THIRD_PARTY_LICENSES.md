# Third-party licenses

Nothing listed here is included in this repository. You download it yourself, and then **the license of its owner applies to you**. Read it before you use it, above all for business purposes, and pay for it if it says so.

As of December 26, 2026:

| Component | Used by | License | Note |
| --- | --- | --- | --- |
| [Python](https://docs.python.org/3/license.html) | Experiments 1, 2, 4 and 5, and the small web server | PSF License | Only the standard library is used |
| [FFmpeg](https://www.ffmpeg.org/legal.html) | Experiment 3 | LGPL 2.1 or later, or GPL | If a build contains GPL parts, the GPL applies to all of it. `ffmpeg -version` shows `--enable-gpl` in that case |
| [x264](https://videolan.org/developers/x264.php) | Experiment 3, as `libx264` inside FFmpeg | GPL, or a commercial license | So the script needs an FFmpeg build under the GPL |
| [Wan2.2](https://github.com/Wan-Video/Wan2.2) | **Not used here.** Experiments 1, 4 and 5 only calculate with its published figures | Apache 2.0 | |

## Two traps

**The program is free, but the format may not be.** H.264, the video format in experiment 3, is covered by patents, no matter which program writes it. For companies that stream H.264 and take a new license, the patent pool Via LA has charged [much higher fees since 2026](https://www.streamingmedia.com/Articles/News/Online-Video-News/H.264-Streaming-Fees-What-Changed-Whos-Affected-and-What-It-Means-173935.aspx), depending on their size. If you plan a commercial service, ask a specialist before you start.

**A tool and its model have two licenses.** If you continue with real video or voice models, look up the license of the code *and* of the model weights. Some may not be used commercially, some are only free up to a certain revenue, and some aren't valid in the European Union at all. Appendix F of the article has a list.
