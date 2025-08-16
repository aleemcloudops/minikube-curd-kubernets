// server.js (frontend)
const express = require('express');
const axios = require('axios');
const app = express();
const PORT = 3000;

// Use backend-service DNS name from Kubernetes
const API = 'http://backend-service:5000';

app.use(express.static('public'));
app.use(express.json());

// Example endpoint to fetch notes from backend
app.get('/api/notes', async (req, res) => {
  try {
    const response = await axios.get(`${API}/api/notes`);
    res.json(response.data);
  } catch (error) {
    res.status(500).json({ error: 'Cannot fetch notes' });
  }
});

app.listen(PORT, () => {
  console.log(`Frontend running on port ${PORT}`);
});

