---
title: "What time is it on the moon?"
subtitle: "Existential Hope in Practice"
author: "Existential Hope, Philip Linden"
date: "2026-12-09"
url: "https://theexistentialhope.substack.com/p/what-time-is-it-on-the-moon"
---

In the ***Existential Hope in Practice*** essay series, our fellows write about concrete ideas and practical examples of how to build a great future.

---

# **What time is it on the moon?**

**By Philip Linden**

[![](https://substackcdn.com/image/fetch/$s_!Wc0X!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F1b00894b-f06d-47c1-9039-34530c1c96f5_1600x1024.jpeg)](https://substackcdn.com/image/fetch/$s_!Wc0X!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F1b00894b-f06d-47c1-9039-34530c1c96f5_1600x1024.jpeg)

**In brief:**

- Different machines will soon need to coordinate on the Moon and agree on when and where things happen.
- On Earth, that agreement mostly comes from the Global Navigation Satellite System (GNSS). GNSS barely reaches the Moon, and there’s no Moon version yet.
- The default plan is a GNSS for the Moon: big, expensive and owned by a few. It will work, but it won’t stretch to Mars and beyond.
- Another path is cheap, open clocks that any mission can carry, which together grow into a shared network nobody owns.
- A student team has built a flight-ready clock for under $10,000.

---

## **A traffic problem at the south pole**

Shackleton Crater, at the Moon’s south pole, 2038. A cargo tug prepares for landing, thrusters firing downward to slow its descent. Dust and debris is kicked up by the blast and strewn skyward in all directions. The moon’s dust, however, is not a mere nuisance. Imagine microscopic razor blades of chemically reactive glass that sticks to everything. Without a thick atmosphere to slow it down, the particles rain down across the landscape for kilometers around.

A short drive away from the landing pad, a rover trolls home to recharge. The rover is oblivious to the cargo tug. It was built by a different company, in a different country, for a completely different purpose. Lunar dust would wreak havoc on its drivetrain and accumulate on its solar arrays, an accidentally lethal situation.

The lander’s operator has obtained a permit to protect itself and others from disaster: the landing zone is reserved between 10:00 and 10:20 with a hazardous dust advisory in effect. To stay safe, both machines have to agree on two things: exactly where the zone is, and exactly when 10:00 is. From here, Earth sits out of view and relayed signals take more than a second to cross the distance at the speed of light. The machines must decide for themselves what to do. Whether or not something goes awry, there must be a trusted record of who was where, and when.

This scenario isn’t far-fetched. Over the next decade, space agencies from the US, China, Europe, India and Japan, along with a growing number of companies, plan to send landers, rovers and eventually astronauts to the Moon. Many are heading to the same region near the south pole, because craters there that never see sunlight hold frozen water, which can be turned into drinking water, oxygen and rocket fuel.

Machines at the Moon will need to work with others they’ve never met, and weren’t designed to ever expect. Landing, avoiding collisions, trading trading services and resources like power all depend on something often taken for granted on Earth: a shared reference frame in space and time.

## **Global navigation works for Earth, but doesn’t scale well**

The Global Navigation Satellite System (GNSS), a collection of satellite constellations each carrying ultra-precise atomic clocks constantly broadcasting signals to Earth, is the foundation of modern navigation systems and computer networks. Your phone picks up several of these signals and measures how long each one took to arrive. Since radio signals travel at the speed of light, that delay tells your phone how far away each satellite is, and from those distances it works out where you are. Every system listening to the same satellites ends up with the same clock and the same map. In other words, every system using GNSS can orient itself relative to the same reference frame.

This is why the timing has to be so precise. Light travels 300,000,000 meters per second, so a measurement that’s off by 0.000001 seconds becomes hundreds of meters off from the true position. And all that assumes that the signal heard on the receiving side is legitimate and reliable.

This paradox of trust shaped the system as we know it today. The US government, Europe, Russia and China all run their own GNSS satellites, partly so they don’t have to depend on each other. Until 2000, the US deliberately made civilian navigation signals less accurate. Contested regions are flooded with signal jammers rendering some GNSS receivers useless.

Either way, GNSS is undoubtedly a cornerstone of modern infrastructure on Earth. For lunar activities, it’s not that simple. GNSS satellites were built to serve Earth, in orbit and facing the surface. The Moon is about 20 times farther away from them than Earth, and never directly in line with the signal broadcasts. A NASA experiment did catch GPS signals on the lunar surface in 2025, but only faintly. Anything on the far side of the Moon, or with Earth below its horizon, can’t hear them at all.

On top of that is the problem of delay. A signal takes about 1.3 seconds to travel from Earth to the Moon, so a lunar machine can’t just ask Earth what time it is and get an instant answer. Moreover, clocks tick faster where gravity is weaker, and the Moon’s gravity is weaker than Earth’s. A clock on the Moon gains about 56 millionths of a second of drift over 24 hours compared with a clock on Earth. That sounds trivial, but at the speed of light that drift translates to more than 16 kilometers a day.

## **The obvious fix: a GNSS for the Moon**

The default plan is to build the same thing again: satellites orbiting the Moon, broadcasting time to everything below. Europe has already hired companies to build one, and others are drawing up their own plans. Like GNSS, these systems are paid for by governments and run by a few large companies. They will work. But there are three reasons to want better.

First, every system is shaped by the place it was built for. A lunar GNSS will be designed for the Earth-Moon neighborhood, with its clocks checked and corrected against master clocks back on Earth, as GNSS clocks are today. That works when Earth is a second away. At Mars, a signal from Earth takes between 3 and 22 minutes to arrive, and a system that leans on corrections from home stops working.

Second, early choices tend to stick. Long ago, countries each picked their own electrical plug, and travelers still carry adapters. Early programmers stored years as two digits to save memory, and fixing that before the year 2000 cost billions. Whatever we build for the Moon now will likely become the foundation for what comes after, including missions much farther out.

Third, a system with a few owners can be switched off, priced out of reach or degraded, as civilian GNSS once was. On a Moon shared by many countries and companies, relying on one provider means trusting that provider forever.

---

[Subscribe now](https://theexistentialhope.substack.com/subscribe?)

---

## **What we could have instead**

Picture the Moon around 2050, busy with missions from many countries and companies. In the future I want to live in, their shared time works like a public commons: no single owner can switch it off, price small missions out of it or tamper with it. Any mission can join, and none is forced to use one provider.

Think of a town that relies on one clock tower, compared with a town where everyone wears a watch. If the tower stops, everyone is lost. In the second town, neighbors can compare watches, and the more people join, the more reliable the shared time gets. Instead of a few satellites handing time down, each mission could carry its own decent clock and check it against the missions around it. Back at the south pole, the lander and the rover could compare clocks directly, with no one on Earth to ask.

Machines could even keep time differently from us. Humans use time zones because we can only follow one clock at a time. Machines can follow several. A group of robots building a landing pad could start a private clock just for that job and stay precisely in step with each other, the way a band plays in time with its drummer, not the clock on the wall. When the job is done, they drop that clock and translate their records into common lunar time. That’s bookkeeping, not a leash: they don’t need a constant line to a central clock to do the work.

Nobody knows yet whether this is the right design. The point is that the options go far beyond one big system.

With lunar GPS projects already underway, it might seem too late for anyone else to have a say. Most people assume navigation needs something like GNSS, that it can’t be built cheaply, and that government contractors have it covered. Big players aim for the best: a traditional atomic clock built for space costs $200,000 to $500,000, and a cheaper, less precise option isn’t worth their trouble. Universities and startups assume the problem is out of their reach, so they don’t try.

Building anything for the Moon is hard, but the opportunity sits exactly where it isn’t worth it for the big players and looks impossible for the small ones.

## **A clock anyone can build**

My attempt to open the door is the Space Time Card. It started from the Open Compute Project’s Time Card, an open source clock system designed to upgrade regular desktop computers into ultra-precise timekeepers for data centers. Space, in this view, is “just” a very hostile data center. Add a chip-scale atomic clock, a tiny version that costs a few thousand dollars instead of a few hundred thousand, and you get a flight-ready timing module for under $10,000, built with undergraduates at the Rochester Institute of Technology.

It aims for *good enough*, on purpose. It also splits a huge problem into pieces (the clock, the software that steers it, the connections to the spacecraft and, later, radios that let cards talk to each other) so different teams can work on them in parallel. More teams means more cards, and more cards means more ideas tested in space.

I have heard this story before. In 1999, two professors defined a small, standard satellite, reportedly sized around a Beanie Baby box. For years, these CubeSats were dismissed as toys. Engineering made them good enough for serious work, and they opened space to people who could never afford a traditional satellite.

Every Space Time Card that flies gives its own mission usable time from day one. Together, the cards are the start of the town where everyone wears a watch: a shared network that grows with each mission, with control staying in the hands of the people using it.

## **Why start now, on the Moon**

The Moon is close: a signal crosses in about 1.3 seconds, a spacecraft in a few days. If a new approach fails there, we can send backups and try again. Mars won’t be so forgiving. And since timing sits underneath almost everything a mission does, the lessons learned here will shape everything beyond.

There’s an economic reason too. Today, reaching the Moon is so expensive that missions only buy the most proven parts. As launches get cheaper, trying cheaper hardware will make sense, but by then the expensive design will be the standard everyone has built around.

The Moon is where those lessons are cheapest to learn.

## **Challenge accepted**

The cheaper hardware might turn out not to be good enough, and the expensive systems might be the only approach that works. That’s worth finding out by trying, not by running an analysis and deciding never to try. A card that costs under $10,000 can fail and still teach us something.

If we sit this out, the answer will be chosen by a few large organizations that may not share our values. Helping build the system everyone will rely on is the better path.

If you’re a student or an engineer, the door is open. This problem is hard, it’s solvable, and more hands will solve it faster. Challenge accepted.

---

[Subscribe now](https://theexistentialhope.substack.com/subscribe?)

---

### About the author

**[Philip Linden](https://www.linkedin.com/in/philiplinden/)** is a co-creator of Epoch, an open-source precision timing project for lunar and cislunar missions, developed with Ashley Kosak under the Open Lunar Foundation. Its first flight demonstration is scheduled for 2027.

---

Thanks for reading Existential Hope!

[Share](https://theexistentialhope.substack.com/p/what-time-is-it-on-the-moon?utm_source=substack&utm_medium=email&utm_content=share&action=share)
