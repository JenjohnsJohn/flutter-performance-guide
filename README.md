# flutter-performance-guide

Flutter frame-budget guide with an offline percentile calculator.

**Developer preview · MIT**

Profile a fixed scroll on the same physical device with `flutter run --profile`. Warm the image cache first. Capture build and raster durations in milliseconds for each frame in the [example format](example.csv). Measure stages separately because the pipeline overlaps them. A stage above the frame budget is a diagnostic signal. It does not directly count dropped display frames.

Compare a baseline and one change. High build time suggests checking repeated work in build. High raster time suggests inspecting image size, clipping and compositing. Report device, refresh rate, sample size and the nearest-rank p95 for each stage. The supplied data is synthetic.

## Check locally

```sh
python3 -m unittest
python3 frames.py example.csv 60
```

See [next steps](ROADMAP.md) and [contribution guidance](CONTRIBUTING.md).
