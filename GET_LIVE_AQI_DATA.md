# How to Get Accurate Live AQI Data

## Problem
Your application shows **AQI 29 (calculated)** while reference sites like aqi.in show **AQI 61 (live)**.

## Root Cause
The WAQI API (World Air Quality Index) requires an API token to return live AQI data from actual monitoring stations. Without a token, the API returns "Invalid key" and your app falls back to calculating AQI from OpenWeather pollutant data, which is less accurate.

## Solution

### Step 1: Get Free WAQI API Token

1. Go to: **https://aqicn.org/data-platform/token/**
2. Sign up for a free account (email required)
3. Get your API token from the dashboard
4. **Free tier benefits:**
   - Without token: 300 requests/month
   - With token: 10,000 requests/month

### Step 2: Configure the Token

Open your `.env` file and replace the placeholder:

```env
# Before
WAQI_API_KEY=your_waqi_token_here

# After (replace with your actual token)
WAQI_API_KEY=7f396fa0e8a30e561d05810906d5ed1a
```

### Step 3: Restart the Backend

```bash
# Stop the current backend server (Ctrl+C in terminal)
# Restart it
cd backend
python run.py
```

### Step 4: Verify Live Data

Test the AQI endpoint:
```bash
curl http://localhost:5000/api/aqi/current?city=Bengaluru
```

You should now see:
- **Source:** "WAQI (World Air Quality Index)" instead of "Calculated from OpenWeather"
- **AQI Value:** Closer to reference sites like aqi.in
- **Pollutants:** Live monitoring data

## Why WAQI API?

WAQI (World Air Quality Index) aggregates data from:
- Government monitoring stations (CPCB in India)
- Private monitoring networks
- Real-time sensor data

This provides **actual measured AQI** rather than calculated estimates.

## Alternative: CPCB Direct API

If WAQI doesn't work for your city, you can also try the CPCB (Central Pollution Control Board) API:

1. Visit: https://cpcb.nic.in/
2. Register for API access
3. Configure CPCB_API_KEY in .env

## Current Data Sources (Priority Order)

1. **WAQI API** (with token) - Live monitoring data ✅ Best
2. **OpenWeather pollutants** - Calculated AQI using CPCB standards ⚠️ Fallback
3. **Database cache** - Previously saved data ⚠️ Stale

## Troubleshooting

### Issue: Still getting calculated AQI after adding token

**Check:**
1. Token is correctly set in `.env` (no spaces, correct format)
2. Backend server is restarted after changing `.env`
3. Token is valid (check WAQI dashboard)

**Test WAQI API directly:**
```bash
curl "https://api.waqi.info/search/?keyword=Bangalore&token=YOUR_TOKEN"
```

### Issue: WAQI doesn't have data for your city

**Solution:**
- WAQI may not have monitoring stations in all cities
- The app will automatically fall back to calculated AQI
- Consider adding CPCB API for Indian cities

### Issue: Token expired or invalid

**Solution:**
- Regenerate token from WAQI dashboard
- Update `.env` with new token
- Restart backend

## Expected Results After Fix

**Before (Current):**
```
AQI: 29
Source: Calculated from OpenWeather Air Pollution API
PM2.5: 3.32 µg/m³
```

**After (With WAQI Token):**
```
AQI: 61 (or similar to aqi.in)
Source: WAQI (World Air Quality Index)
PM2.5: 14 µg/m³ (live monitoring data)
```

## Summary

**To get accurate live AQI data like aqi.in:**
1. Get free WAQI token from https://aqicn.org/data-platform/token/
2. Add token to `.env` file as `WAQI_API_KEY=your_token`
3. Restart backend server
4. Verify live data is being returned

This is the only reliable way to get accurate, live AQI data from actual monitoring stations.
