# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Users

Friends and family of a person admitted to a care centre. Mostly young people and a mix of all ages, opening a WhatsApp link on their phone to pick an afternoon to visit. Two administrators (the patient's partner and a close friend) manage days, notes and the visitor list.

## Product Purpose

Spread visits across the week so the patient always has company and is never overwhelmed. Success: every afternoon covered, no slot over capacity, the family knows who is coming without chasing anyone.

## Positioning

A private, invite-only visiting rota for one person, built by friends for friends: everyone can see who else is going, which turns signing up into a gesture of companionship rather than a booking.

## Operating Context

Opened from a WhatsApp invite link, installed to the home screen as a PWA. Used in short moments (choose a day, confirm, done). Reminders arrive as push notifications the evening before and two hours before. Admins export the schedule to Excel.

## Capabilities and Constraints

- Monthly calendar, 1-hour afternoon slots (default 16–20 h), max groups per slot set by admins.
- Visitors join once with name and phone; they can cancel their own visits only.
- Admins sign in with Google: block days or slots, open extra slots, daily note, delete visits, change photo, title and welcome message, export Excel.
- Catalan and Spanish, switchable.
- Single static `index.html`, no build step; Firebase (Firestore, Auth) backend; GitHub Pages hosting.
- The repository is public: no patient name, admin emails or personal data in code.

## Brand Commitments

The title, photo and welcome message are set by the admins at runtime; the code ships no personal name.

## Evidence on Hand

No real photos in the repo; the patient photo is uploaded by an admin. No testimonials or claims are to be invented.

## Product Principles

- Companionship first: show who is going, warmly.
- One tap closer to a visit: the calendar is the home screen.
- Never clinical, never sad, never childish.
- Respect privacy: phones visible only to admins.

## Accessibility & Inclusion

Mixed ages including older relatives: generous tap targets, legible type, clear contrast, no meaning by colour alone.
