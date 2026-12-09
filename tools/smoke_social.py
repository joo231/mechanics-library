import http.cookiejar
import re
import urllib.parse
import urllib.request

cj = http.cookiejar.CookieJar()
op = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cj))


def get(url):
    with op.open(url) as r:
        return r.read().decode("utf-8", "replace")


def post(url, data):
    body = urllib.parse.urlencode(data).encode()
    req = urllib.request.Request(url, data=body, method="POST")
    req.add_header("Content-Type", "application/x-www-form-urlencoded")
    with op.open(req) as r:
        return r.geturl(), r.read().decode("utf-8", "replace")


html = get("http://127.0.0.1:8000/accounts/register/")
csrf = re.search(r'name="csrfmiddlewaretoken" value="([^"]+)"', html).group(1)
user = "tester_ml_001"
url, html = post(
    "http://127.0.0.1:8000/accounts/register/",
    {
        "csrfmiddlewaretoken": csrf,
        "username": user,
        "email": f"{user}@example.com",
        "password1": "Str0ngPass!!99",
        "password2": "Str0ngPass!!99",
    },
)
print("register", url)

html = get("http://127.0.0.1:8000/m/core-loop/")
csrf = re.search(r'name="csrfmiddlewaretoken" value="([^"]+)"', html).group(1)
post("http://127.0.0.1:8000/m/core-loop/like/", {"csrfmiddlewaretoken": csrf})
print("like ok")

html = get("http://127.0.0.1:8000/m/core-loop/")
csrf = re.search(r'name="csrfmiddlewaretoken" value="([^"]+)"', html).group(1)
post(
    "http://127.0.0.1:8000/m/core-loop/comment/",
    {"csrfmiddlewaretoken": csrf, "body": "Great study card."},
)
print("comment", "Great study card." in get("http://127.0.0.1:8000/m/core-loop/"))

html = get("http://127.0.0.1:8000/m/core-loop/")
csrf = re.search(r'name="csrfmiddlewaretoken" value="([^"]+)"', html).group(1)
post(
    "http://127.0.0.1:8000/m/core-loop/rate/",
    {"csrfmiddlewaretoken": csrf, "score": "5"},
)
print("rate ok")

html = get("http://127.0.0.1:8000/m/core-loop/")
csrf = re.search(r'name="csrfmiddlewaretoken" value="([^"]+)"', html).group(1)
post("http://127.0.0.1:8000/m/core-loop/favorite/", {"csrfmiddlewaretoken": csrf})
html = get("http://127.0.0.1:8000/favorites/")
print("favorites", "Core Loop" in html)
