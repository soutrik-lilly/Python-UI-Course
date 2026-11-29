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

    * trying to access http URL using https

        ```
        (lkif-review-board) L108170@J46MWFHQCQ mysite % curl -sS https://127.0.0.1:8000/ ; echo "exit code: $?"

        curl: (35) LibreSSL/3.3.6: error:1404B42E:SSL routines:ST_CONNECT:tlsv1 alert protocol version
        exit code: 35
        ```

    * nslookup or dig example.com

        ```
        (lkif-review-board) L108170@J46MWFHQCQ mysite % dig example.com

        ; <<>> DiG 9.10.6 <<>> example.com
        ;; global options: +cmd
        ;; Got answer:
        ;; ->>HEADER<<- opcode: QUERY, status: NOERROR, id: 27135
        ;; flags: qr rd ra; QUERY: 1, ANSWER: 2, AUTHORITY: 0, ADDITIONAL: 1

        ;; OPT PSEUDOSECTION:
        ; EDNS: version: 0, flags:; udp: 512
        ;; QUESTION SECTION:
        ;example.com.                   IN      A

        ;; ANSWER SECTION:
        example.com.            65      IN      A       172.66.147.243
        example.com.            65      IN      A       104.20.23.154

        ;; Query time: 11 msec
        ;; SERVER: 100.64.0.1#53(100.64.0.1)
        ;; WHEN: Sun Nov 29 14:05:51 IST 2026
        ;; MSG SIZE  rcvd: 72

        (lkif-review-board) L108170@J46MWFHQCQ mysite % nslookup  example.com
        Server:         100.64.0.1
        Address:        100.64.0.1#53

        Non-authoritative answer:
        Name:   example.com
        Address: 172.66.147.243
        Name:   example.com
        Address: 104.20.23.154

        ```

    * check curl verbose output

        ```
        (lkif-review-board) L108170@J46MWFHQCQ mysite % curl -v https://example.com/
        ```

    * check headers

        ```
        (lkif-review-board) L108170@J46MWFHQCQ mysite % curl -I https://example.com/
        ```

    * check with -s and -i - silent and include headers

        ```
        (lkif-review-board) L108170@J46MWFHQCQ mysite % curl -s -i https://example.com/
        ```

## WEB CHECKLIST

    ```
    START: "the site is down"
        |
        v

    1. Does the name resolve?            dig NAME
        |  no --> DNS problem. Wrong or missing record. Owner: whoever runs DNS.
        v  yes
    2. Can I connect?                    curl -v URL
        |  exit 7 (refused)  --> nothing is listening at that door. Owner: start the program.
        |  exit 28 (timeout) --> program frozen, or a firewall drops packets.
        v  connected
    3. Is the certificate fine?          curl -v https://...   (look at the error text)
        |  failed --> chain, name, dates, or SNI (table in 6.3). Owner: usually the operator.
        v  fine
    4. What status does it return?       curl -I URL
        |  4xx --> the request or permission is wrong. Owner: the caller.
        |  5xx --> the application failed. Owner: the operator.
        v  2xx
    5. Does the page work for everyone?  Tab through it; look at the accessibility tree
            no --> missing names, roles or focus. Owner: whoever wrote the page.
        v  yes
    END: "the site works for everyone"
    ```
