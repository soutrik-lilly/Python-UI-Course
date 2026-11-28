# Module B cheat sheet: htmx 2.0.11 with FastAPI

## The idea in one line
Words in your HTML make htmx send a request. The server answers with a small piece of HTML. htmx puts it where you said.

## Setup in five lines
```
mkdir -p htmx-lab/app/templates htmx-lab/app/static/vendor && cd htmx-lab && touch app/__init__.py
(add pyproject.toml, then)   uv sync --group dev
curl -L -o app/static/vendor/htmx.min.js https://raw.githubusercontent.com/bigskysoftware/htmx/v2.0.11/dist/htmx.min.js
openssl dgst -sha384 -binary app/static/vendor/htmx.min.js | openssl base64 -A    # must be 2OatzQy1H+Zd/IIrjr1TcuDGqLXeHhbooAyJY1KdQMKnr4LZ22k31GBLdYKHmVjg
uv run uvicorn app.main:app --reload
```

## The attributes you use
| Word | Meaning |
| --- | --- |
| `hx-get` `hx-post` | send this request when triggered |
| `hx-target="#id"` | where the answer goes (`this`, `closest tr`, `next`, `previous`, `find` also work) |
| `hx-swap="..."` | how: `innerHTML` (default) `outerHTML` `beforebegin` `afterbegin` `beforeend` `afterend` `delete` `none` |
| `hx-trigger="..."` | when: default is click (button), change (text box), submit (form) |
| `hx-include="#id"` | also send another element's value |
| `hx-vals='{"a":"1"}'` | also send these values |
| `hx-push-url="true"` | put the address in the address bar |
| `hx-indicator="#id"` | which element gets the class `htmx-request` while it works |
| `hx-disabled-elt="this"` | turn the button off while it works |
| `hx-swap-oob="true"` | (in the reply) put this piece in the element with the same id |

## Trigger words
`input changed delay:300ms` is the search recipe. `changed` = only if the text changed. `delay:300ms` = wait until the person pauses. `load` = once when it appears. `every 2s` = repeat.

## What a request carries
`HX-Request: true` always. `HX-Target` and `HX-Trigger` only if the element has an `id`. Values: a text box sends its own value (needs a `name`); a form sends all its fields; a POST also sends the fields of the form around it; a GET does not.

## Reply headers and statuses
| You send | htmx does |
| --- | --- |
| `204` (use `Response(status_code=204)`) | nothing, no error (polling: nothing changed) |
| `200`, `3xx` | swaps the answer in |
| `4xx`, `5xx` | **does not swap**; fires `htmx:responseError` |
| `409`, `422` | swapped only if `responseHandling` in the meta tag says so |
| connection fails | fires `htmx:sendError` |
| header `HX-Trigger: {"showToast":{"message":"..."}}` | fires the event `showToast`; values are on `event.detail` |
| `286` | stops polling (docs) |

## Server rules
1. htmx endpoints return **HTML fragments**, not JSON.
2. A URL you push must give a **whole page** to a normal visit: `if request.headers.get("HX-Request") == "true"`.
3. Give form fields a **default** (`= ""`) so your code, not FastAPI, answers a bad form.
4. Poll with the version you know; answer **204** when nothing changed.
5. A replacement element must repeat its own `hx-trigger`, or polling stops.
6. A table row sent out of band needs `<template>`.
7. Read only `HX-Request` on the server (htmx 4 changes `HX-Target` and `HX-Trigger`).

## Security
Keep our own copy of the file and check its fingerprint. Keep indicator CSS in your own file and set `{"includeIndicatorStyles": false}`. Under a strict policy, `hx-on:` and trigger filters like `keyup[key=='Enter']` do not work (the filter is ignored and the request fires on every key).

## htmx 4 in one table
| | 2.0.11 (ours) | 4.x |
| --- | --- | --- |
| parent attributes | inherited | only with `:inherited` |
| 4xx and 5xx | not swapped | swapped (not 204, 304) |
| error event | `htmx:responseError` | `htmx:response:error` |
