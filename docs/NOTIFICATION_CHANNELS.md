# Notification channels and cost

- Browser: the open dashboard plays a local sound after the operator enables it. No telephony provider or marginal message cost; no guarantee when the tab is closed, muted or suspended.
- Telegram: use the standard Bot API, a bot account/token, internet and authorized chat IDs. Standard rate-limited messaging is the low-cost option; do not enable optional paid broadcasts. Hosting and connectivity are separate. See https://core.telegram.org/bots/api.
- WhatsApp: a real Business/API sender and often approved templates are needed. Twilio lists USD 0.005 per inbound or outbound message, plus applicable Meta template fees. Pricing depends on destination/category and provider. https://www.twilio.com/en-us/whatsapp/pricing and https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing
- SMS: Twilio's US reference base is USD 0.0083 per segment, before carrier, phone-number or compliance fees. Country and encoding change the billed number of segments. https://www.twilio.com/en-us/sms/pricing/us
- Phone: PSTN voice is paid; check destination, per-minute rate and number rental. No reliable free PSTN integration is claimed. A private SIP deployment can avoid PSTN fees only for enrolled SIP endpoints; infrastructure and internet still apply. https://www.twilio.com/en-us/voice/pricing/us and https://developer.signalwire.com/freeswitch/

WhatsApp, SMS and voice are evaluated only, not implemented or advertised as active. Recommended defense demo: browser sound plus Telegram. Provider acceptance, delivery and receipt are distinct. A real bot account must be tested by the operator.
