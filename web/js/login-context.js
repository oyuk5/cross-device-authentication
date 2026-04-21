// Reusable login-context collector.
// Import and call collectLoginContext() on login, registration,
// or any shop page that needs this data.
//
// NOTE: Device type and OS/browser detection are derived from
// userAgent string parsing, this is approximate. Modern browsers
// (especially on mobile) may misreport or spoof the UA string.
// consider a server-side UA library
// (e.g. ua-parser in Python) as a fallback or primary source.



/* Example usage:
import { collectLoginContext } from "./loginContext.js";

After login succeeds:
await collectLoginContext();
*/


import { ApiSender } from './api.js'; // adjust path to api.js

const contextSender = new ApiSender('/api/v1/login-context'); // adjust to route

/**
 * Parses the userAgent string to detect device type.
 * Returns: "mobile" | "tablet" | "desktop"
 */
function detectDeviceType(ua) {
  if (/tablet|ipad|playbook|silk/i.test(ua)) return "tablet";
  if (/mobi|android|iphone|ipod|blackberry|opera mini|iemobile/i.test(ua)) return "mobile";
  return "desktop";
}

/**
 * Parses the userAgent string to detect OS.
 */
function detectOS(ua) {
  if (/windows nt/i.test(ua))  return "Windows";
  if (/mac os x|macos/i.test(ua) && !/iphone|ipad/i.test(ua)) return "macOS";
  if (/android/i.test(ua))     return "Android";
  if (/iphone|ipad|ipod/i.test(ua)) return "iOS";
  if (/linux/i.test(ua))       return "Linux";
  return "Unknown";
}

/**
 * Parses the userAgent string to detect browser.
 */
function detectBrowser(ua) {
  if (/edg\//i.test(ua))    return "Edge";
  if (/chrome|crios/i.test(ua) && !/opr\//i.test(ua)) return "Chrome";
  if (/firefox|fxios/i.test(ua)) return "Firefox";
  if (/safari/i.test(ua) && !/chrome/i.test(ua)) return "Safari";
  if (/opr\/|opera/i.test(ua))   return "Opera";
  return "Unknown";
}

/**
 * Builds login-context payload.
 */
export function buildLoginContext() {
  const ua = navigator.userAgent;

  return {
    user_agent:          ua,
    device_type:         detectDeviceType(ua),
    os_name:             detectOS(ua),
    browser_name:        detectBrowser(ua),
    login_timestamp_utc: new Date().toISOString(),
    timezone:            Intl.DateTimeFormat().resolvedOptions().timeZone,
  };
}

/**
 * Collects context and sends via existing ApiSender.
 */
export async function collectLoginContext() {
  const payload = buildLoginContext();
  
  // For login context, send directly as it's a single object, not points array
  try {
    const response = await fetch(contextSender.endpoint, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(payload)
    });
    if (!response.ok) {
      throw new Error('HTTP Error: ' + response.status);
    }
    return true;
  } catch (error) {
    console.warn('[loginContext] Failed to send context:', error);
    return false;
  }
}