# Password Requirements

## Current Password Rules

### Minimum Requirements:
- ✅ **Minimum 6 characters** (enforced in frontend)
- ✅ **Must match "Confirm Password"** (enforced in frontend)
- ✅ **No maximum length** (but passwords longer than 72 bytes are automatically handled)

### Technical Details:
- Passwords are hashed with **bcrypt**
- Passwords longer than **72 bytes** are automatically pre-hashed with SHA256 before bcrypt
- This ensures security while working within bcrypt's limitations

---

## What This Means:

### ✅ Valid Passwords:
- `password` (8 characters) ✅
- `mypass123` (9 characters) ✅
- `MySecurePassword123!` (20 characters) ✅
- Very long passwords (automatically handled) ✅

### ❌ Invalid Passwords:
- `pass` (4 characters - too short) ❌
- `12345` (5 characters - too short) ❌
- Passwords that don't match confirm password ❌

---

## Current Validation:

**Frontend (Register.js):**
```javascript
// Minimum 6 characters
if (formData.password.length < 6) {
  setError('Password must be at least 6 characters');
  return;
}

// Must match confirm password
if (formData.password !== formData.confirmPassword) {
  setError('Passwords do not match');
  return;
}
```

**Backend:**
- No explicit length validation (relies on frontend)
- Automatically handles long passwords (>72 bytes)

---

## Summary:

**Password must be:**
- At least **6 characters** long
- Match the "Confirm Password" field
- Can be any length (longer passwords are handled automatically)

**Password can be:**
- Any combination of letters, numbers, and symbols
- Any length (no maximum)
- Case-sensitive

