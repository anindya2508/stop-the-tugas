self.addEventListener("push", (event) => {
  let payload = {};
  if (event.data) {
    try {
      payload = event.data.json();
    } catch {
      payload = { body: event.data.text() };
    }
  }

  event.waitUntil(
    self.registration.showNotification(payload.title || "Stop The Tugas", {
      body: payload.body || payload.message || "Anda memiliki pengingat.",
      data: { url: payload.url || "/" },
    }),
  );
});

self.addEventListener("notificationclick", (event) => {
  event.notification.close();
  const target = new URL(event.notification.data?.url || "/", self.location.origin);
  if (target.origin !== self.location.origin) {
    return;
  }

  event.waitUntil(self.clients.openWindow(target.href));
});
