---
title: "A Decade Wrapped"
collection: portfolio
excerpt: "A scrolling data story built from ten years of my Spotify streaming history: every day, every concert, and how my taste changed."
date: 2026-12-07
tags:
  - data storytelling
  - d3.js
  - python
  - pandas
  - flask
  - spotify
---
[<i class="fab fa-github" aria-hidden="true"></i> View Code on GitHub](https://github.com/tommygarner/spotify-wrapped-9years){: .btn .btn--primary}
[<i class="fas fa-play" aria-hidden="true"></i> Live Site](https://spotify-wrapped-9years.onrender.com/){: .btn}

Spotify Wrapped covers one year. I requested my full extended streaming history and built the version I actually wanted: ten years, 124,748 streams, and about 4,900 hours, told as a story instead of a dashboard. Fair warning: it's a little exposing (yes, it knows I played 64 Christmas songs on November 8), but I hope you enjoy the storytelling.

![Every day of the decade](/images/decade-wrapped-calendar.jpg)
*Every day since September 2016. The tour steps through moments like my biggest day, longest streak, and the week Juice WRLD died.*

A Python build script cleans the raw export with pandas and turns it into one JSON file. It finds the stories in the data: turning points where my taste shifted, songs I came back to after years away, my long tail of 9,800 artists, and which artists I listened to more after seeing them live. Artwork, genres, and 30-second previews come from the Spotify, Deezer, MusicBrainz, and iTunes APIs and are cached between builds.

![Concert nights](/images/decade-wrapped-concerts.jpg)
*58 concerts on the same calendar, each with a short clip from my own videos and how much I played the artist the month after.*

The front end is 38 slides built with D3. A soundtrack plays songs from each era as you scroll, the top 10 songs and artists count down with audio, and the last slide draws a shareable card. Every slide fits on one screen, and on phones the longer slides split into pages you swipe through. A small Flask app serves the site on Render.
