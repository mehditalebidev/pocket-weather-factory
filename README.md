# Pocket Weather Factory

A small weather toy. Turn the dials for temperature, clouds, rain, wind, time of day and mist. A miniature village reacts: flowers open in the sun, puddles form in the rain, snow covers the roofs, and lightning needs a cloudy sky. Each weather mix gets a name, for example "Rain at Lantern Hour". The whole app is one `index.html` file.

## Features

- Six dials, with the state in the URL (for example `?temp=-15&cloud=100&rain=100`), so you can share a weather.
- A smoke test with Chromium: `python3 test_weather.py`.
- A second version of the same idea is in [pocket-weather-factory-opus](https://github.com/mehditalebidev/pocket-weather-factory-opus).

## Run it locally

The app is plain HTML, CSS and JavaScript. It has no build step.

1. Clone the repository.
2. Start a static file server:

   ```bash
   python3 -m http.server 8000 --directory .
   ```

3. Open <http://localhost:8000>.

## Contributing

Contributions are welcome.

1. Fork the repository and make a branch for your change.
2. Make your change. Run `python3 test_weather.py` and make sure that it passes.
3. Do not commit secrets, `.env` files or personal data.
4. Open a pull request. Describe what you changed and why.

For a large change, open an issue first so that we can discuss it.

## License

MIT. See [LICENSE](LICENSE).
