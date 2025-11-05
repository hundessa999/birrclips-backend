const axios = require('axios');
const TELEGRAM_BOT_TOKEN = process.env.TELEGRAM_BOT_TOKEN || 'YOUR_BOT_TOKEN';
const TELEGRAM_CHAT_ID = process.env.TELEGRAM_CHAT_ID || 'ADMIN_CHAT_ID';

async function sendToTelegram(screenshot) {
  try {
    await axios.post(`https://api.telegram.org/bot${TELEGRAM_BOT_TOKEN}/sendMessage`, {
      chat_id: TELEGRAM_CHAT_ID,
      text: `New payment screenshot received:\n${screenshot}`
    });
  } catch (e) {
    console.error('Telegram send error', e.message);
  }
}

module.exports = { sendToTelegram };
