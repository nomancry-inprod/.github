---
title: Getting Started with nc
description: Install nc v0.0.41, write a small program with pre/post contracts, defer, and FakeClock injection, then run nc check, nc test, and nc build.
---

In this tutorial, you will install `nc v0.0.41`, create a small `.nc` program that uses `pre`/`post` contracts, `defer`, and `provide { FakeClock }`, and run it through `nc check`, `nc test`, and `nc build`.

## 1. Install `nc v0.0.41`

### Option A: `setup-nc` (GitHub Actions / Shell)

```yaml
- uses: nomancry-inprod/setup-nc@main
  with:
    version: "0.0.41"
```

### Option B: `homebrew-tap` (macOS and Linux)

```bash
brew tap nomancry-inprod/tap
brew install nc
```

### Option C: `scoop-bucket` (Windows)

```powershell
scoop bucket add nomancry https://github.com/nomancry-inprod/scoop-bucket
scoop install nc
```

Confirm the installed version:

```bash
nc --version
```

## 2. Write Your First `.nc` Program

Create `main.nc`. It enforces a non-negative duration with `pre` and a monotonic guarantee with `post`, schedules cleanup with `defer`, and isolates time reads using `provide { FakeClock }` during testing.

```nc ignore -- tutorial sketch
fn record_elapsed(start_ms: i64, duration_ms: i64) -> i64
  pre  duration_ms >= 0
  post result >= start_ms
{
  defer log("completed elapsed-time calculation");
  return start_ms + duration_ms;
}

test "deterministic elapsed time with FakeClock" {
  provide { FakeClock } {
    let start = FakeClock.now_ms();
    FakeClock.advance_ms(250);
    let end = record_elapsed(start, 250);
    assert(end == start + 250);
  }
}

fn main() {
  log(record_elapsed(0, 250));
}
```

## 3. Check, Test, and Build

```bash
nc check main.nc
nc test main.nc
nc build main.nc
```

## Next Steps

- Run the full 6-daemon stack and inspect storage, vault, gateway, and metrics in [Running the Stack](/how-to/running-the-stack/).
- Review the 15-repository inventory in [Ecosystem Matrix](/reference/ecosystem-matrix/).
