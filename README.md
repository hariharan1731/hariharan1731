<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/banner-light.svg">
  <img alt="Hariharan B. I build software that can account for what it did." src="assets/banner-dark.svg" width="100%">
</picture>

<p align="center">
  <a href="https://proj-three-kappa.vercel.app"><b>Portfolio</b></a> &nbsp;·&nbsp;
  <a href="https://linkedin.com/in/hariharan17128"><b>LinkedIn</b></a> &nbsp;·&nbsp;
  <a href="mailto:hariharanb953@gmail.com"><b>Email</b></a>
</p>

I'm a Computer Science and Engineering undergraduate at SRM IST Tiruchirappalli, currently a **Software Developer Intern at the Centre for Digital Infrastructure (CDI), NIT Tiruchirappalli**. I build backend systems, iOS apps and intelligent tools, and I care about system architecture. I'm drawn to the parts of software where being wrong has a cost: money and stock that must reconcile, bookings that must never collide, and AI that has to ask before it acts. 

## Current role

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/internship-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/internship-light.svg">
  <img alt="Current role: Software Developer Intern, Centre for Digital Infrastructure, NIT Tiruchirappalli, Winter 2026" src="assets/internship-dark.svg" width="100%">
</picture>

**Software Developer Intern** · Centre for Digital Infrastructure (CDI), NIT Tiruchirappalli · 4–31 December 2026, onsite. Project work at CDI is institutional and isn't published here.

## Principles I build by

- **The database is the last line of defence.** Constraints, triggers and row locks should hold even when application code is wrong.
- **History is append-only.** Corrections are new records, so every number can be traced back to where it came from.
- **AI proposes, deterministic code disposes.** Model output is validated, shown to a person and approved before it changes anything.
- **Measure, then claim.** Every figure on this page comes from a test run, a coverage report or the GitHub API.

## Selected work

<a href="https://github.com/hariharan1731/order-to-audit">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/card-order-to-audit-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/card-order-to-audit-light.svg">
  <img alt="Order-to-Audit: purchase to payment on append-only ledgers. 593 tests, 94.5% line coverage." src="assets/card-order-to-audit-dark.svg" width="100%">
</picture>
</a>

**[Order-to-Audit](https://github.com/hariharan1731/order-to-audit)**: Purchase → production → order → invoice → payment → audit log for a food manufacturer. Gapless GST invoices, row-locked dispatch, idempotent forms, and database triggers that make history impossible to edit. [Case study](https://github.com/hariharan1731/order-to-audit/blob/main/docs/CASE_STUDY.md) · [Threat model](https://github.com/hariharan1731/order-to-audit/blob/main/docs/THREAT_MODEL.md)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/card-smart-ev-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/card-smart-ev-light.svg">
  <img alt="Smart EV: EV charging slot booking where Postgres prevents double bookings. 48 tests." src="assets/card-smart-ev-dark.svg" width="100%">
</picture>

**Smart EV** *(source private; a public-safe edition is in progress)*: Native SwiftUI app for booking EV chargers. A GiST exclusion constraint makes overlapping bookings impossible at the database level, wallet debits run server-side, and Razorpay payments are signature-verified in edge functions.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/card-my-fit-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/card-my-fit-light.svg">
  <img alt="My Fit: AI calorie tracker and strength log connected to a Fitbit Air." src="assets/card-my-fit-dark.svg" width="100%">
</picture>

**My Fit** *(source private; preparing a public release)*: The fitness app I use every day. It logs food from a photo, voice, barcode or text, estimates Indian food with reference tables, reads Fitbit Air data via HealthKit, and streams live heart rate over Bluetooth LE.

<a href="https://github.com/hariharan1731/portfolio">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/card-portfolio-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/card-portfolio-light.svg">
  <img alt="Portfolio: React site with a tested, rate-limited contact endpoint and zero axe violations." src="assets/card-portfolio-dark.svg" width="100%">
</picture>
</a>

**[Portfolio](https://github.com/hariharan1731/portfolio)**: React + Vite on Vercel, with a serverless contact endpoint (validation, honeypot, throttling) and automated accessibility checks on desktop and mobile. [Live](https://proj-three-kappa.vercel.app)

## By the numbers

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/metrics-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/metrics-light.svg">
  <img alt="653 automated tests, 94.5% backend line coverage, 4 shipped projects, 0 leaked secrets in history" src="assets/metrics-dark.svg" width="100%">
</picture>

*Tests: Order-to-Audit 593, Smart EV 48, Portfolio 12. Coverage: JaCoCo on Order-to-Audit. Secret scan: gitleaks over the full history of every public repository. Measured 13 Dec 2026.*

## Toolbox, by where I've shipped it

| Area | Tools | Shipped in |
|---|---|---|
| Backend | Java 21, Spring Boot, Spring Security, JPA, PostgreSQL, Flyway | Order-to-Audit |
| iOS | Swift, SwiftUI, SwiftData, HealthKit, Core Bluetooth, WidgetKit | My Fit, Smart EV |
| Cloud and data | Supabase (Postgres, RLS, Realtime, Edge Functions), Vercel | Smart EV, Portfolio |
| Web | React, Vite, Node.js, Thymeleaf | Portfolio, Order-to-Audit |
| AI | Gemini API, Apple Foundation Models | My Fit |
| Quality | JUnit 5, Testcontainers, Playwright, axe-core, Swift Testing, GitHub Actions | All of the above |

## Now

- **JARVIS**: Designing a privacy-first AI developer assistant for macOS, where Gemini proposes and local, deterministic code decides. The architecture and threat model are written, and the feasibility spikes (M0) are running. There's no working app yet.
- **Open source**: Working toward my first pull requests in projects I already depend on.

## Background

Software Developer Intern, CDI, NIT Tiruchirappalli (Dec 2026) · Full-stack developer intern, Marcello, Trichy (June–July 2026) · IEEE Student Member · Internshala Student Partner

## Activity

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/activity-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/activity-light.svg">
  <img alt="Weekly GitHub contributions over the last year" src="assets/activity-dark.svg" width="100%">
</picture>

*Redrawn every Monday by a GitHub Action from the GitHub GraphQL API.*

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/footer-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/footer-light.svg">
  <img alt="Record events, never overwrite them." src="assets/footer-dark.svg" width="100%">
</picture>
