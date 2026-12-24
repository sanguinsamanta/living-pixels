# Living Pixels

Five pixel art wallpapers for Windows that live through the day with you. The sun comes up when it does outside, sets when it really sets, and small surprises turn up when you aren't looking for them.

They're free, need no account, and run without internet.

**[See them live in your browser](https://sanguinsamanta.github.io/living-pixels/)** · **[Install in 5 minutes](#install-no-experience-needed)** · **[Common questions](#common-questions)**

---

## The wallpapers

### Pixel Beach

![A day at Pixel Beach](previews/pixel-beach.gif)

Palms, coral shallows and rolling waves. A lighthouse and a campfire take over after dark. Look out for a leaping whale, a glowing tide and turtle hatchlings.

**[Try it live](https://sanguinsamanta.github.io/living-pixels/wallpapers/pixel-beach/)** · **[Download Pixel Beach](../../raw/main/downloads/Pixel-Beach-Lively.zip)**

### Bengal River

![A day on the Bengal River](previews/bengal-river.gif)

A wide river with one tiny village on the horizon. A lone sailboat drifts through now and then, with a lantern lit at night. Look out for river dolphins, sky lanterns and an old paddle steamer.

**[Try it live](https://sanguinsamanta.github.io/living-pixels/wallpapers/bengal-river/)** · **[Download Bengal River](../../raw/main/downloads/Bengal-River-Lively.zip)**

### Mountain Lake

![A day at Mountain Lake](previews/mountain-lake.gif)

Snowy peaks mirrored in a lake, with changing weather. Look out for an aurora, a curious fox and a hot-air balloon.

**[Try it live](https://sanguinsamanta.github.io/living-pixels/wallpapers/mountain-lake/)** · **[Download Mountain Lake](../../raw/main/downloads/Mountain-Lake-Lively.zip)**

### Cabin Study

![A day in the Cabin Study](previews/cabin-study.gif)

She studies, codes, sips tea and takes breaks. Her cat walks on the keyboard, pushes things off the desk and steals her chair. There's a forest and changing weather outside the window.

**[Try it live](https://sanguinsamanta.github.io/living-pixels/wallpapers/cabin-study/)** · **[Download Cabin Study](../../raw/main/downloads/Cabin-Study-Lively.zip)**

### Metro Town

![A day in Metro Town](previews/metro-town.gif)

A small Japanese neighbourhood under a raised railway. A train stops every five minutes by your clock, and people get off and on. Look out for fireworks, a fox lantern parade and something very large behind the buildings.

**[Try it live](https://sanguinsamanta.github.io/living-pixels/wallpapers/metro-town/)** · **[Download Metro Town](../../raw/main/downloads/Metro-Town-Lively.zip)**

*Each preview squeezes a whole day into nine seconds. On your desktop, everything moves at real speed.*

---

## Install (no experience needed)

You need a Windows 10 or 11 computer and **Lively Wallpaper**, a free app that shows moving wallpapers.

1. **Install Lively** from its [official page](https://github.com/rocksdanister/lively). If it asks to install "WebView2", say yes.
2. **Download a wallpaper** using any download link above. You'll get a `.zip` file. **Don't open or unzip it.**
3. **Drag the zip file** onto the Lively window.
4. **Click the wallpaper's picture** in Lively. It appears on your desktop.
5. **Turn on "Start with Windows"** in Lively's settings, so it comes back after a restart.

You can close the Lively window afterwards. Just don't exit it from the small icons near the clock.

## Change the settings

In Lively, right-click the wallpaper and choose **Customise**.

| Setting | What it does | Which wallpapers |
|---|---|---|
| **Set my location by hand** | Makes sunrise and sunset match your town. Tick it, then set latitude and longitude. | All |
| **Show play bar** | Shows a bar that plays a whole day in a minute and previews the surprises | All |
| **Weather** | Changes by itself through the day, or stays on the weather you pick | Mountain Lake, Cabin Study, Metro Town |
| **Low power mode** | Uses less of your computer, for older machines | Mountain Lake, Cabin Study, Metro Town |

**To find your latitude and longitude,** right-click your town in Google Maps. The two numbers at the top are the ones you need, in that order.

## Common questions

**Will it slow down my computer?**
It shouldn't. On a real Windows PC running one in Lively, Task Manager showed about **0.1% CPU and 98 MB of memory**. Yours may differ a little with your computer and the wallpaper you pick. Lively also pauses wallpapers while a fullscreen game or app is running.

**Does it need the internet?**
No, only to download it.

**Does it collect anything about me?**
No. The wallpapers send nothing anywhere. Sunrise and sunset are worked out on your own computer.

**Is the weather real?**
No. It's made up, but believable: misty mornings that clear, storms that build in the afternoon, snow mostly in the cold months.

**The sunset time is wrong.**
The wallpaper guesses your location from your Windows time zone, which can be far from where you live. Set your location by hand, as shown above.

**The zip won't import.**
Check that you downloaded the zip from a link above, not the green **Code** button. That one downloads the whole project, which Lively can't open.

**There's a bar at the bottom of my desktop.**
Right-click the wallpaper in Lively, choose **Customise** and untick **Show play bar**.

**Does it work on Mac or Linux?**
Lively is only for Windows. You can still enjoy the [live versions](https://sanguinsamanta.github.io/living-pixels/) in any modern browser.

**How do I remove one?**
Right-click it in Lively and choose delete.

---

## For developers

### Tech stack

| Part | What's used |
|---|---|
| Language | Plain JavaScript, HTML and CSS |
| Drawing | Canvas 2D, written pixel by pixel into one small buffer (about 320×180) and scaled up |
| Art | Drawn entirely in code, with no image files or sprite sheets |
| Frameworks and libraries | None |
| Build step | None: each wallpaper is a single `index.html` |
| Sunrise and sunset | NOAA solar equations, worked out offline |
| Location | Time zone matched to city coordinates from the IANA time zone database |
| Wallpaper host | [Lively Wallpaper](https://github.com/rocksdanister/lively) |
| Packaging | A short Python script, standard library only |
| Live demo | GitHub Pages |

### How it stays light

- It draws about 58,000 pixels a frame, not the two million of a full HD screen.
- It runs at 12 frames a second, which suits pixel art.
- Sky and lighting are redrawn only when the time or weather has moved enough to notice.
- Drawing stops while the page is hidden.
- Three of the wallpapers lower their own frame rate if drawing gets slow.

### Project layout

```
wallpapers/     one folder per wallpaper
  <name>/
    index.html              the whole wallpaper
    LivelyInfo.json         name and description shown in Lively
    LivelyProperties.json   the options under Customise
    thumbnail.jpg
downloads/      zips ready to drag into Lively
previews/       the animations on this page
tools/          package.py, which builds the zips
index.html      the live demo page
```

### Try it or change it

Open any `wallpapers/<name>/index.html` in a browser. Press **Play** to watch a day, or **H** to hide the bar.

After a change, rebuild the zips:

```
python tools/package.py
```

The colours of the day are in a table called `K` near the top of each script, one row per time of day. It's the easiest place to start experimenting.

## Credits

- [Lively Wallpaper](https://github.com/rocksdanister/lively) by rocksdanister runs these on the desktop. This project isn't affiliated with it.
- Sign lettering in Metro Town comes from DotGothic16 and Noto Sans CJK. See [THIRD_PARTY.md](THIRD_PARTY.md).
- Every shop, sign and character is invented.
- Designed by [sanguinsamanta](https://github.com/sanguinsamanta).

## Licence

Living Pixels is shared under [Creative Commons Attribution-NonCommercial 4.0](https://creativecommons.org/licenses/by-nc/4.0/). In short:

- **You can** use the wallpapers, share them, and change them.
- **You must** credit [sanguinsamanta](https://github.com/sanguinsamanta), link to the licence, and say if you changed anything.
- **You can't** use them commercially, which includes selling them.

The full terms are in [LICENSE](LICENSE). The third-party material in [THIRD_PARTY.md](THIRD_PARTY.md) keeps its own licences.
