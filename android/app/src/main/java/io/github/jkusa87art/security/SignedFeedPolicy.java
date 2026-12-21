// GPL-3.0-only. Production policy is intentionally closed until an independently
// managed feed-only signing key and reviewed publication channel are provisioned.
package io.github.jkusa87art.security;
import java.io.File;
import java.util.Base64;

final class SignedFeedPolicy {
    static final String PUBLIC_SPKI_BASE64="";
    static final long MIN_SEQUENCE=1;
    static final String SOURCE="https://jkusa87-art.github.io/ai-security/indicators/android-v1.phf";
    static boolean configured(){return !PUBLIC_SPKI_BASE64.isEmpty();}
    static SignedHashFeed open(File directory)throws Exception {
        if(!configured())throw new IllegalStateException("feed_unconfigured");
        return new SignedHashFeed(directory,Base64.getDecoder().decode(PUBLIC_SPKI_BASE64),MIN_SEQUENCE);
    }
}
