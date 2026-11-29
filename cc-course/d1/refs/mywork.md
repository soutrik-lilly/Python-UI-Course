## My Work

* first I created an index.html file

    ```
    cat > index.html <<'EOF'
    <!doctype html>
    <html lang="en">
    <head><meta charset="utf-8"><title>Corner Cup</title></head>
    <body><h1>Corner Cup</h1><p>Small-batch coffee.</p></body>
    </html>
    EOF
    ```

* then I started a local server to view the page

    ```
    lkif-review-board) L108170@J46MWFHQCQ mysite % python3 -m http.server --bind 127.0.0.1 8000
    Serving HTTP on 127.0.0.1 port 8000 (http://127.0.0.1:8000/) ...
    127.0.0.1 - - [29/Nov/2026 12:54:29] "GET / HTTP/1.1" 200 -
    ```

* test what is in the port

    ```
    lkif-review-board) L108170@J46MWFHQCQ mysite % lsof -nP -iTCP:8000 -sTCP:LISTEN
    COMMAND     PID    USER   FD   TYPE             DEVICE SIZE/OFF NODE NAME
    python3.1 36873 L108170    3u  IPv4 0x8d4b4fdb532d9f8f      0t0  TCP 127.0.0.1:8000 (LISTEN)
    ```

* curl invalid URL

    ```
    curl -sS http://no-such-name.invalid/ ; echo "exit code: $?"

    curl: (6) Could not resolve host: no-such-name.invalid
    exit code: 6
    ```

* connect to port no one is listening

    ```
    (lkif-review-board) L108170@J46MWFHQCQ mysite % curl -sS http://127.0.0.1:9999/ ; echo "exit code: $?"

    curl: (7) Failed to connect to 127.0.0.1 port 9999 after 0 ms: Couldn't connect to server
    exit code: 7
    ```
