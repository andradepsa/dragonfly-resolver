# Dragonfly Resolver Project

This is the project for the Dragonfly Resolver app for the Microsoft Store.

## What it does

The app has one purpose:

- Register a URL and get its Dragonfly code; or
- Look up a Dragonfly code and get the URL.

## API

It uses the public API at https://d-fly.pages.dev/resolver, with no sign-in required:

- `POST /api/register` — register a URL and get a Dragonfly code
- `GET /api/resolve/Dragonfly-<12>` — look up a code and get the URL
- `/r/<code>` — open the URL for a code

## Status

Initial project only. The app itself has not been created yet.
