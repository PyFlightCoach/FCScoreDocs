# Proposed API

!!! warning "This is a proposal"
    The Flight Coach Score API described here is **proposed** and open for comment. It runs on our
    development server so that you can try it, but routes and fields may still change before it is
    released. Tell us what works for you and what does not.

The API lets other applications use Flight Coach Score's analysis: split a flight into manoeuvres,
score it, store it in a pilot's Flight Coach Score account, and work with schedules written in OLAN.
An API key is optional. With one, call the API from your application's **server**, not from a
web page or an app on a phone, because the key must stay secret. Without one, any application can
call it, with a smaller limit.

| | Address |
| --- | --- |
| Development server (to try the API) | `https://flightcoach.org/api_dev/` |
| Interactive reference (every route, field and status code) | [`https://flightcoach.org/api_dev/docs`](https://flightcoach.org/api_dev/docs) |
| Machine-readable schema | `https://flightcoach.org/api_dev/openapi.json` |
| Production (when released) | `https://flightcoach.org/api/` |

All routes are under `/v1`. Requests and answers are JSON, except flight uploads, which are
`multipart/form-data`.

## What you can do

- **Score a flight.** Send an ArduPilot `.bin` log or an AcroWRX file and the schedule it was flown
  to. Flight Coach Score splits it into manoeuvres and scores each one, as the web site does.
- **Split only.** Get the start and end time of each manoeuvre without scoring.
- **Store a flight** in the pilot's Flight Coach Score account, so it appears in their flight list,
  leaderboards and competitions.
- **Use schedules from OLAN.** Find the stored schedule that flies an OLAN sequence, or create one,
  so that unknowns and new sequences can be scored.
- **Draw templates from OLAN**: the path a perfect flight of each figure follows, laid out in the box.
- **Score a manoeuvre again** later, for example with a newer analysis version, without sending the
  flight again.

## Access

Two things identify a request: your application, by its API key if it has one, and the user, by
their token.

**Your API key** is optional. It identifies your application and gives it its own limit on heavy
requests. We issue it to you, together with the *scopes* it may use:

| Scope | Allows |
| --- | --- |
| `analysis` | Scoring and splitting flights; scoring manoeuvres again |
| `templates` | Templates from OLAN |
| `schedules` | Creating schedules from OLAN |
| `flights` | Storing flights |

Rules, the public schedules, the flying sites and the version need no particular scope. Send the key with every
request as `Authorization: Bearer <key>` (or `X-API-Key: <key>`). Keep it on your server, and
tell us at once if it may have leaked: we can issue a new one and withdraw the old. A wrong key is
refused; it is not treated as no key.

**Without a key** every route is open, as analysing a flight on the web site is. Each caller may run
two heavy requests at once: each signed-in user separately, otherwise each internet address. Job
handles and packages are then tied to no application, so keep them private as you would a key, and
flights you store do not name your application.

**The user's token** is needed for anything that writes to Flight Coach Score (creating
schedules, storing flights). Your users are Flight Coach Score users. Each makes a **personal API
token** on their profile page (Profile, *API tokens*), choosing what it allows (*Create sequences*,
*Upload flights*) and how long it lasts, and pastes it into your application. Send it as
`X-User-Token: fcs_...` alongside your key.

A request that writes must be allowed by **both**: your key's scope (when you send a key), and the user's own rights in
Flight Coach Score. A user stores their own flights; a contest director may also store flights for
other pilots, exactly as on the web site. A user can revoke a token at any
time, and it then stops working at once. `GET /v1/user` tells you whose token you have.

## Concepts

**Rule sets.** `F3A`, `IAC`, `IMAC`, `CIVA` and their glider variants decide how figures are judged.
`GET /v1/rules` lists them. Rule sets with **classes** (IAC: primary, sportsman, intermediate,
advanced, unlimited) list them as the `category` option; the class decides the box and the
sequence-level score.

**Organisations.** Every schedule belongs to an organisation, for example `IAC`, `BAPower`, `ama`
or `f3a`, under one rule set. An organisation is not a class. Organisation names are unique across
rule sets.

**Schedules.** A schedule is a sequence of manoeuvres with their K factors. **Public** schedules
(`GET /v1/schedules`) can be used by anyone. A schedule a user creates from OLAN is **private** to
them until a flight of it is stored, or a competition round that uses it opens; it then becomes
public. This keeps unknown sequences hidden until they have been flown.

**Analysis version.** Every score says which version of the analysis produced it (`fa_version`).
Scores of different versions are not comparable; `GET /v1/version` gives the current one.

**Packages.** Each scored manoeuvre comes with a *package*: an opaque, signed text that holds what
is needed to store or re-score it. Store it as it is; you cannot read or change it, and a changed
package is refused. Packages are tied to your API key (or, without one, to no application). A
17-manoeuvre flight's packages total about 3.6 MB.

## Walk-through: score and store a flight

The examples use `curl`, with your key in `$KEY` and the user's token in `$TOKEN`. Without a key,
leave out the `Authorization` header.

**1. Find the schedule.**

```sh
curl -H "Authorization: Bearer $KEY" "https://flightcoach.org/api_dev/v1/schedules?rules=F3A"
```

Each schedule has an `id`, `name`, `rules`, `organisation`, `type`, the number of manoeuvres and
the total K. `GET /v1/schedules/{id}` adds the manoeuvres and, where stored, the OLAN.

**2. Find the flying site**, if you do not have the box yourself (`.bin` logs only; an AcroWRX file holds
its box).

```sh
curl -H "Authorization: Bearer $KEY" "https://flightcoach.org/api_dev/v1/sites?lat=52.83&lng=-0.71"
curl -H "Authorization: Bearer $KEY" "https://flightcoach.org/api_dev/v1/sites?name=buckminster"
```

This searches the shared Flight Coach site list by position (the nearest first, within `radius_m`, 5000 metres
unless you say otherwise), by the words in its `name`, or both. The answer has at most 20 sites, each with an
`id`, `country`, `region`, `name`, `box` and the box itself as `origin`. One place can have several boxes that
face different ways, so let the pilot choose.

Start the job with the site's `id` as `site_id`. The box then stands at the height of the ground in the log
itself, as on the web site. You can send the `origin` from the answer instead, for example to adjust it, but its
`alt` comes from a map and can be some metres off the log's own height, which moves the box up or down.

The site data belongs to Flight Coach. Use it to score flights through this API; do not copy the list or pass
it on.

**3. Start a job** with the flight file.

```sh
curl -H "Authorization: Bearer $KEY" \
  -F format=bin -F file=@flight.bin -F schedule_id=<id> \
  -F 'origin={"lat": 51.6416, "lng": -2.5257, "alt": 9.4, "heading": -38.4}' \
  https://flightcoach.org/api_dev/v1/jobs
```

For a flying site from the list, send `-F site_id=<id>` instead of the `origin`.

| Field | Meaning |
| --- | --- |
| `file` | The flight: an ArduPilot `.bin` log or an AcroWRX file |
| `format` | `bin` or `acrowrx` |
| `schedule_id` | The schedule it was flown to. Optional for AcroWRX files (see [AcroWRX files](#acrowrx-files)) |
| `site_id` | `bin` only, instead of `origin`: a flying site's `id` from `GET /v1/sites`. A log that ends more than 5 km from the site is refused |
| `origin` | `bin` only, unless you send `site_id`: where the box is, as JSON. `lat` and `lng` of the pilot's position at the box origin in degrees, `alt` its height above sea level in metres, `heading` the direction the box points (away from the pilot) in degrees from north, and optionally `move_north`, `move_east`, `move_down` in metres |
| `elevation` | `acrowrx` only: the ground height at the box in metres (the file holds the box itself) |
| `mode` | `score` (the default) or `split` |

The answer is `202` with a `job` handle and `poll_after_seconds`.

**4. Poll the job** at the interval it gives (2 seconds while it runs).

```sh
curl -H "Authorization: Bearer $KEY" https://flightcoach.org/api_dev/v1/jobs/<job>
```

The answer has a `phase` (`preparing`, `segmenting`, `analysing`, `complete`, `failed`,
`cancelled`), `progress`, and once known:

- `split`: each manoeuvre's `start` and `stop` in seconds of flight time, the end of the take-off,
  the start of the landing, and the direction flown;
- `manoeuvres`: the state of each manoeuvre (`complete`, `failed` ...).

**Keep polling until `poll_after_seconds` is null.** A job that is not polled for 15 seconds is
cancelled, so that abandoned work stops. A P27 flight takes about two minutes to score. To stop a
job yourself, `DELETE /v1/jobs/<job>`.

**5. Fetch each scored manoeuvre.**

```sh
curl -H "Authorization: Bearer $KEY" https://flightcoach.org/api_dev/v1/jobs/<job>/manoeuvres/1
```

| Field | Meaning |
| --- | --- |
| `index`, `name`, `short_name`, `k` | Which manoeuvre and its K factor |
| `fa_version` | The analysis version that scored it |
| `score` | The usual score: `total` out of 10 (difficulty 3, not truncated) and `presentation` (below) |
| `scores` | The score at difficulties 1 to 3, each with and without truncation to half points |
| `elements` | The start and stop of each element of the manoeuvre in flight time |
| `package` | The package, to store or re-score it |

Results stay available for about an hour after the last poll. For IAC and IMAC the line before a
figure is judged with that figure, so a figure's result waits (409) until the figure before it is
finished. For rule sets that score box placement once per sequence (IAC, IMAC, CIVA), a figure's
box deduction is given as `presentation` and is not in its `total`; for F3A it is in the `total`.

The API gives the scores, not the detail of where points were lost. To see that, open the flight in
Flight Coach Score once it is stored.

**6. Store the flight** as the user.

```sh
curl -H "Authorization: Bearer $KEY" -H "X-User-Token: $TOKEN" \
  -H "content-type: application/json" \
  -d '{"packages": ["<package 1>", "<package 2>", "..."], "privacy": "view_analysis", "comment": "Practice"}' \
  https://flightcoach.org/api_dev/v1/flights
```

Send the package of every manoeuvre of the flight, in any order. The answer is `201` with the
stored flight's `flight_id`.

| Field | Meaning |
| --- | --- |
| `packages` | Every manoeuvre's package, from one job (re-scored ones are fine, all of one analysis version) |
| `pilot` | Leave out for the user's own flight. A contest director may store a flight for another pilot by giving the pilot's email address or user id |
| `privacy` | Who may see the flight: `basic` (scores), `view_flown` (also the flight path) or `view_analysis` (also the analysis) |
| `comment` | A note kept with the flight |
| `partner_flight_id` | Your own id of the flight, kept with it |
| `acrowrx_flight_id` | For AcroWRX flights: their AcroWRX id. Each is stored once |
| `wind` | `{speed_ms, direction_deg}` if you know it; otherwise it is estimated from the flight |
| `include_original`, `job` | Also store the original flight file, while the job still holds it (about an hour) |
| `bin_md5` | Instead of the file: the MD5 of a log the user already stored a flight from (another sequence of the same recording) |
| `aircraft_id`, `setup_summary` | The user's aircraft the flight was flown with, and its setup summary |

A flight that is already stored is refused (409).

## Logs you parse yourself

If your application reads ArduPilot logs itself, it can send the parsed log instead of the file:
`POST /v1/jobs/data` takes the log's columns (`flight`, as the Flight Coach Score parser produces
them), the box (`origin` or `site_id`), the `schedule_id` and, if you have them, the log's `boot_time` and
`flying_seconds`, as JSON (gzipped with `Content-Encoding: gzip` if you can). The flight is scored
from these columns exactly as the web site scores it. The job then works as above. As the log file
stayed with you, store the flight with `POST /v1/flights/file`: the same JSON as `POST /v1/flights`,
as the form field `flight`, and the log as `file`.

## AcroWRX files

An AcroWRX file carries its sequence as OLAN. If you leave out `schedule_id`, Flight Coach Score
looks for a public schedule of the same class that flies the same figures in the same order, as the
web site does.

If none matches and you send the user's token with `rules`, `organisation` and, where the file does
not give it, `class`, the sequence is created as the user's private schedule from the file's OLAN
(see the next section) and the flight is scored against it. Otherwise the answer is a 422 asking for
`schedule_id`.

## Schedules from OLAN

```sh
curl -H "Authorization: Bearer $KEY" -H "X-User-Token: $TOKEN" -H "content-type: application/json" \
  -d '{"rules": "CIVA", "class": "advanced", "organisation": "British Aerobatics", "olan": "..."}' \
  https://flightcoach.org/api_dev/v1/schedules
```

| Field | Meaning |
| --- | --- |
| `rules` | The rule set |
| `olan` | The sequence in OLAN |
| `organisation` | Required. The organisation it belongs to: an existing one of the rule set, or a new name, which is then created |
| `class` | For rule sets with classes |
| `type` | `known` (the default), `unknown`, `free_known` or `free_unknown`. A `known` from a user who may not create known schedules is saved as `unknown`; see [Who may create a known schedule](../instructions/schedules/index.md#who-may-create-a-known-schedule) {coming-soon} |

If a public schedule of the rule set and class already flies the same figures in the same order,
you get that one (`public: true`) and nothing is created. Otherwise the sequence is built as the web
site builds one and saved as the user's **private** schedule (`public: false`). Use its `id` as the
`schedule_id` of jobs. Sending the same sequence again gives the same schedule. It takes a few
seconds.

## Templates from OLAN

```sh
curl -H "Authorization: Bearer $KEY" -H "content-type: application/json" \
  -d '{"rules": "IAC", "olan": "d 1/2 f 4 hs 1/2 r", "options": {"category": "advanced"}, "wind": "LTOR"}' \
  https://flightcoach.org/api_dev/v1/templates/olan
```

For each figure you get its name, K and a table of the perfect flight path: time `t`, position
`x, y, z` in metres in the box frame (x to the pilot's right, y away from the pilot, z up) and the
attitude as a quaternion `qw, qx, qy, qz`. `fitted` is true when the whole sequence was laid out to
fit the box, each figure starting where the previous one ended. OLAN that cannot be read is a 422
that names the part (`token`) it could not read.

## Scoring a manoeuvre again

`POST /v1/manoeuvres/rescore` with `{"package": "..."}` scores the manoeuvre again with the current
analysis version, without the flight file. Add `"reset_split": true` to split its elements again
from scratch. You get a new result and a new package, which keeps the earlier versions' scores.

## Errors and limits

Errors are JSON with a `detail` that says what is wrong in plain words.

| Status | Meaning |
| --- | --- |
| 400, 422 | The request cannot be used; `detail` says why (a bad origin, unreadable OLAN, an unknown schedule ...) |
| 401 | A wrong API key, or a missing, unknown, revoked or expired user token |
| 403 | Your key does not have the scope, the user's token does not have it, or the user may not do this |
| 404 | Not found, including a job handle that is not yours or has expired |
| 409 | Not ready yet (a result waiting for the figure before it), or already done (a flight already stored) |
| 413 | Too large: requests up to 64 MB |
| 429 | Too many heavy requests at once for your key (or, without a key, for you), or the server is busy: wait for `Retry-After` seconds |
| 502, 503, 504 | A Flight Coach Score service failed, is unavailable or did not answer in time: try again later |

Starting jobs, creating schedules, templates and rescoring are *heavy*: each key may run a few at
once (usually two); without a key, each user or internet address may run two. Polling and fetching
results are not limited in this way.

## What we keep

Your API key is stored only as a hash. The gateway keeps no copy of user tokens, flight files or
results: a job's flight and results stay on the analysis server for about an hour after the last
poll and are then deleted. Only flights you store, and schedules created from OLAN, are kept in
Flight Coach Score, in the user's account and under their privacy setting.

## Feedback

This is a proposal, and we would like to hear from you: what your application needs to do, what
is missing or awkward, and what you would name differently. In particular:

- whether the scores alone are enough, or you need the detail of where points were lost;
- whether personal API tokens suit your users, or you would rather have "Sign in with Flight Coach
  Score";
- how you would like to be told about changes.

To get a key for the development server (you can also try it without one), or to send feedback,
contact Flight Coach Score.
