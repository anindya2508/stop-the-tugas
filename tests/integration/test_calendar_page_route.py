def test_calendar_page_route_renders_calendar_template(client):
    for path in ("/kalender", "/kalender.html"):
        response = client.get(path)

        assert response.status_code == 200
        assert b'<main id="app">' in response.data
        assert (
            b'<script type="py" src="/static/py/kalender.py"></script>' in response.data
        )
        assert b'href="/" aria-label="Stop The Tugas - Beranda"' in response.data
        assert b'href="/pengingat">Pengingat</a>' in response.data
        assert b'href="/kalender" aria-current="page">Kalender</a>' in response.data
        assert b'href="/materi">Materi</a>' in response.data
        assert b'const workerUrl = "/static/js/sw.js"' in response.data
        assert b'new URL("/sw.js", location.origin)' in response.data


def test_calendar_service_worker_is_served_from_static_js(client):
    response = client.get("/static/js/sw.js")

    assert response.status_code == 200
    assert b'addEventListener("push"' in response.data
