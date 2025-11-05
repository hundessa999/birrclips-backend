const express = require('express');
const bodyParser = require('body-parser');
const { generateVideo } = require('./services/videoService');
const { sendToTelegram } = require('./services/telegramService');

const app = express();
app.use(bodyParser.json());

app.post('/create-video', async (req, res) => {
  const { script, language } = req.body;
  const { video_url, media_list } = await generateVideo(script, language);
  res.json({ video_url, media_list });
});

app.post('/payment', async (req, res) => {
  const { screenshot } = req.body;
  await sendToTelegram(screenshot);
  res.json({ status: 'sent' });
});

const PORT = process.env.PORT || 5000;
app.listen(PORT, () => console.log(`Server running on port ${PORT}`));
