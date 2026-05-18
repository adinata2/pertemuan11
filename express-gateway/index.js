const express = require('express');
const axios = require('axios');
const app = express();
const PORT = 3087;

app.use(express.json());

const ML_SERVICE_URL = 'http://localhost:8000';

app.post('/api/analyze-vitals', async (req, res) => {
    const { userId, sensorData } = req.body;

    try {
        const mlResponse = await axios.post(`${ML_SERVICE_URL}/predict`, {
            features: sensorData,
            user_id: userId
        }, { timeout: 5000 });

        res.json({
            user_id: userId,
            sensor_input: sensorData,
            ai_analysis: mlResponse.data,
            timestamp: new Date().toISOString()
        });

    } catch (error) {
        if (error.code === 'ECONNREFUSED' || error.response === undefined) {
            res.status(503).json({ 
                error: 'Service Machine Learning sedang tidak tersedia.' 
            });
        } else {
            res.status(500).json({ error: error.message });
        }
    }
});

app.listen(PORT, () => {
    console.log(`Express Gateway Service berjalan di port ${PORT}`);
});