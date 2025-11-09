# Fix Login Issue

## Problem
You registered with the old password hashing (bcrypt), but now we're using a different method (pbkdf2_sha256). The login can't verify your old password.

## Solution: Re-register Your Account

Since you just registered, the easiest fix is to create a new account:

1. **Go to registration page**
2. **Use a different email** (or the same one if you can delete the old account)
3. **Register again** with the new password system
4. **Login** with the new account

---

## Alternative: Make Password Verification Backward Compatible

If you want to keep your existing account, we can make the system support both old and new password formats. But re-registering is simpler.

---

## Quick Fix Steps

1. **Start backend server correctly:**
   ```powershell
   uvicorn main:app --reload
   ```
   (NOT `python app.py` - that file doesn't exist)

2. **Re-register your account** with a new email or delete the old one

3. **Login** with the new account

---

## Why This Happened

We switched from `bcrypt` to `pbkdf2_sha256` to fix the 72-byte password limit issue. Your old account was created with bcrypt, so it can't login with the new system.

