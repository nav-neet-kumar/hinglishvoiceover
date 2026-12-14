const GITHUB_DISPATCH_URL =
  "https://api.github.com/repos/nav-neet-kumar/hinglishvoiceover/actions/workflows/daily_reel.yml/dispatches";

async function sendTelegramMessage(botToken, chatId, text) {
  await fetch(`https://api.telegram.org/bot${botToken}/sendMessage`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ chat_id: chatId, text }),
  });
}

async function triggerWorkflow(env, chatId, topic = "") {
  const payload = topic ? { ref: "main", inputs: { topic } } : { ref: "main" };
  const ghResp = await fetch(GITHUB_DISPATCH_URL, {
    method: "POST",
    headers: {
      Authorization: `Bearer ${env.GITHUB_PAT}`,
      Accept: "application/vnd.github+json",
      "Content-Type": "application/json",
      "User-Agent": "TechWestNews-Telegram-Worker",
      "X-GitHub-Api-Version": "2022-11-28",
    },
    body: JSON.stringify(payload),
  });

  if (ghResp.ok) {
    const label = topic ? `topic "${topic}"` : "Daily Tech Reel Audio";
    await sendTelegramMessage(
      env.TELEGRAM_BOT_TOKEN,
      chatId,
      `Started ${label}! Files will arrive here in ~1 minute.`
    );
  } else {
    const errText = (await ghResp.text()).slice(0, 300);
    await sendTelegramMessage(
      env.TELEGRAM_BOT_TOKEN,
      chatId,
      `Failed to start workflow (GitHub ${ghResp.status}): ${errText}`
    );
  }
}

export default {
  async fetch(request, env) {
    if (request.method !== "POST") {
      return new Response("OK", { status: 200 });
    }

    if (env.WEBHOOK_SECRET) {
      const incomingSecret = request.headers.get("X-Telegram-Bot-Api-Secret-Token");
      if (incomingSecret !== env.WEBHOOK_SECRET) {
        return new Response("Unauthorized", { status: 401 });
      }
    }

    let update;
    try {
      update = await request.json();
    } catch {
      return new Response("Bad Request", { status: 400 });
    }

    const message = update.message || update.channel_post;
    if (!message || !message.text) {
      return new Response("OK", { status: 200 });
    }

    const chatId = String(message.chat?.id ?? "");
    if (chatId !== String(env.TELEGRAM_CHAT_ID)) {
      return new Response("OK", { status: 200 });
    }

    const trimmed = message.text.trim();
    const firstSpace = trimmed.search(/\s/);
    const rawCmd = firstSpace === -1 ? trimmed : trimmed.slice(0, firstSpace);
    const command = rawCmd.split("@")[0].toLowerCase();
    const argText = firstSpace === -1 ? "" : trimmed.slice(firstSpace).trim();

    if (command === "/start" || command === "/help") {
      await sendTelegramMessage(
        env.TELEGRAM_BOT_TOKEN,
        chatId,
        "TechWestNews bot commands:\n• /run or /news — Daily 5-story tech roundup\n• /topic <subject> — Custom Reel on any tech topic"
      );
      return new Response("OK", { status: 200 });
    }

    if (command === "/run" || command === "/news") {
      await triggerWorkflow(env, chatId);
      return new Response("OK", { status: 200 });
    }

    if (command === "/topic") {
      if (!argText) {
        await sendTelegramMessage(
          env.TELEGRAM_BOT_TOKEN,
          chatId,
          "Usage: /topic <subject>\nExample: /topic India AI semiconductor chip news"
        );
        return new Response("OK", { status: 200 });
      }
      await triggerWorkflow(env, chatId, argText.slice(0, 200));
    }

    return new Response("OK", { status: 200 });
  },
};
