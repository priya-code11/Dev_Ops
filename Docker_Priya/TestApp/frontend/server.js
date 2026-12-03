const express = require('express');
const path = require('path');
const app = express();
const PORT = process.env.PORT || 3000;
const BACKEND_URL = process.env.BACKEND_URL || 'http://backend:5000';

app.use(express.urlencoded({ extended: true }));
app.use(express.json());
app.use(express.static(path.join(__dirname, 'public')));

app.post('/submit', async (req, res) => {
    try {
        const response = await fetch(`${BACKEND_URL}/api/submit`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(req.body)
        });
        const data = await response.json();
        res.send(`<h3>Response from Backend:</h3><pre>${JSON.stringify(data, null, 2)}</pre>`);
    } catch (error) {
        res.status(500).send(`Error communicating with backend: ${error.message}`);
    }
});

app.listen(PORT, () => {
    console.log(`Frontend server running on port ${PORT}`);
});