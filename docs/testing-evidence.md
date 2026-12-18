# RoamReady Testing Evidence

**Date**: 2026-12-19  
**Test Case**: Vadodara 3-day itinerary (palace, garden interests)  
**Model**: nvidia/nemotron-3-ultra-550b-a55b:free (OpenRouter)  
**Status**: ✅ SUCCESS

---

## Test Summary

Successfully generated a 3-day Vadodara itinerary with:
- ✅ Form input validation
- ✅ Model-generated content with proper labeling
- ✅ Day-by-day structure (3 days for 3-day trip)
- ✅ Activities with reasons and practical notes
- ✅ Exactly one backup per day
- ✅ Travel estimates labeled as approximate
- ✅ Packing list (10 items)
- ✅ Verification reminder displayed

---

## Screenshots

### 1. Form Input
**File**: `screenshots/01-form-input.png`  
**Description**: User enters Vadodara, dates (25-12-2026 to 27-12-2026), and interests (palace, garden)

![Form Input](screenshots/01-form-input.png)

**Observations**:
- All four required fields present
- Date pickers working correctly
- Interests field accepts comma-separated values
- Generate Itinerary button enabled

---

### 2. Day 1 — Activities
**File**: `screenshots/02-day1-activities.png`  
**Description**: First day shows "Royal Heritage & Grand Palaces" theme with Laxmi Vilas Palace and Maharaja Fateh Singh Museum

![Day 1 Activities](screenshots/02-day1-activities.png)

**Observations**:
- ✅ "Model-generated draft" label visible
- ✅ "Verify current details" notice displayed
- ✅ Date heading: 2026-12-25
- ✅ Theme: "Royal Heritage & Grand Palaces"
- ✅ Activities include names, reasons, and practical notes
- ✅ Opening hours mentioned (but labeled as suggestions)

---

### 3. Day 1 — Backup and Estimate
**File**: `screenshots/03-day1-backup-estimate.png`  
**Description**: Day 1 shows backup activity (Baroda Museum) and travel estimate

![Day 1 Backup](screenshots/03-day1-backup-estimate.png)

**Observations**:
- ✅ Exactly one backup activity per day
- ✅ Backup clearly labeled with blue left border
- ✅ Travel estimate in green box
- ✅ Estimate includes approximate costs (₹50–100 per ride)
- ✅ Estimate labeled as approximate

---

### 4. Day 2 — Activities
**File**: `screenshots/04-day2-activities.png`  
**Description**: Second day shows "Gardens, Nature & Culture" theme with Sayaji Baug, Baroda Museum, and Ajwa Nimeta Dam

![Day 2 Activities](screenshots/04-day2-activities.png)

**Observations**:
- ✅ Date heading: 2026-12-26
- ✅ Theme: "Gardens, Nature & Culture"
- ✅ Multiple activities with detailed descriptions
- ✅ Practical notes include opening hours and costs
- ✅ Optional activity marked as such

---

### 5. Day 2 — Backup and Estimate
**File**: `screenshots/05-day2-backup-estimate.png`  
**Description**: Day 2 shows backup activity (Nyaya Mandir) and travel estimate

![Day 2 Backup](screenshots/05-day2-backup-estimate.png)

**Observations**:
- ✅ Backup activity clearly labeled
- ✅ Travel estimate in green box
- ✅ Estimate includes approximate costs (₹50–100, ₹1500–2000)
- ✅ Estimate labeled as approximate

---

### 6. Day 3 — Activities
**File**: `screenshots/06-day3-activities.png`  
**Description**: Third day shows "Spiritual & Architectural Gems + Departure" theme with EME Temple, Sursagar Lake, and Hazira Maqbara

![Day 3 Activities](screenshots/06-day3-activities.png)

**Observations**:
- ✅ Date heading: 2026-12-27
- ✅ Theme: "Spiritual & Architectural Gems + Departure"
- ✅ Activities include practical notes
- ✅ Opening hours mentioned (but labeled as suggestions)

---

### 7. Packing List
**File**: `screenshots/07-packing-list.png`  
**Description**: Final section shows comprehensive packing list with 10 items

![Packing List](screenshots/07-packing-list.png)

**Observations**:
- ✅ Packing list heading visible
- ✅ 10 items listed (within 3–12 range)
- ✅ Items are practical and relevant to the trip
- ✅ Includes weather-specific items (woolens for Dec nights)
- ✅ Includes cultural considerations (modest clothing for temples)

---

## Validation Results

### Schema Compliance
- ✅ Destination: "Vadodara" (matches input)
- ✅ Days: 3 days (matches 3-day trip)
- ✅ Activities: 2–4 per day (all days have 3 activities)
- ✅ Backups: Exactly 1 per day (all days have 1 backup)
- ✅ Packing list: 10 items (within 3–12 range)
- ✅ Travel estimates: Present and labeled as approximate

### UI Compliance
- ✅ Model-generated label displayed
- ✅ Verification reminder displayed
- ✅ All form values preserved
- ✅ Error handling works (tested with invalid dates earlier)
- ✅ Loading state displayed during generation

### Content Quality
- ✅ Activities relevant to interests (palace, garden)
- ✅ Practical notes include useful information
- ✅ Backup activities are reasonable alternatives
- ✅ Travel estimates include approximate costs
- ✅ Packing list is comprehensive and relevant

---

## Issues Encountered and Resolved

### Issue 1: Invalid Trip Duration
**Error**: "Invalid trip request data: body -> end_date: trip duration must be at most 7 calendar days"  
**Cause**: Initial test used 10-day trip (25-12-2026 to 03-01-2027)  
**Resolution**: Reduced to 3-day trip (25-12-2026 to 27-12-2026)  
**Status**: ✅ Resolved — validation working correctly

### Issue 2: Model Not Available
**Error**: "anthropic/claude-3.5-sonnet is no longer available on OpenRouter"  
**Cause**: Model slug no longer supported  
**Resolution**: Switched to `nvidia/nemotron-3-ultra-550b-a55b:free`  
**Status**: ✅ Resolved — improved error message helped identify issue

### Issue 3: Invalid Model ID Format
**Error**: "openrouter:nvidia/nemotron-3-ultra-550b-a55b:free is not a valid model ID"  
**Cause**: Extra `openrouter:` prefix in model slug  
**Resolution**: Removed prefix, used `nvidia/nemotron-3-ultra-550b-a55b:free`  
**Status**: ✅ Resolved — model slug format corrected

---

## Performance

- **Generation Time**: ~30–60 seconds (typical for free tier models)
- **Response Size**: ~3 days × 3 activities + backups + packing list
- **Model**: nvidia/nemotron-3-ultra-550b-a55b:free (free tier)
- **API Calls**: 1 successful call (no retries needed)

---

## Conclusion

✅ **Test PASSED** — RoamReady successfully generated a high-quality 3-day Vadodara itinerary with all required features:
- Proper schema validation
- Model-generated content labeling
- Verification reminders
- Day-by-day structure
- Activities with reasons and practical notes
- Backup activities
- Travel estimates
- Packing list

The app is ready for demo and submission.

---

**Evidence Captured**: 2026-12-19 00:24 IST  
**Tested By**: Copilot Agent  
**Environment**: Windows, Python 3.14, OpenRouter API
