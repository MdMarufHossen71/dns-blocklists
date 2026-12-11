# False-positive review candidates

This report lists blocked domains that overlap with a curated list of
popular legitimate services. It is a **prioritisation aid for human
review**, not proof that a block is wrong and never an automatic
allowlist. Some entries may be intentionally blocked, and many real
false positives involve services that are not in the popular-domain
seed list at all.

If a candidate is a genuine false positive, report it with the domain,
the affected output and a short reproduction. Add a reviewed override
to `config/allowlist.txt` or a source-scoped exception in
`config/source-exceptions.yaml`.

## balanced

- Candidates: 3760
- exact popular domain: 2
- subdomain of popular: 3758
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2001 |
| `amazonaws.com` | 691 |
| `xiaomi.com` | 176 |
| `microsoft.com` | 98 |
| `live.com` | 88 |
| `azurewebsites.net` | 62 |
| `mi.com` | 57 |
| `apple.com` | 37 |
| `samsung.com` | 37 |
| `tiktok.com` | 36 |
| `googleapis.com` | 35 |
| `amazon.com` | 34 |
| `google.com` | 29 |
| `akamaized.net` | 25 |
| `linkedin.com` | 25 |
| `reddit.com` | 21 |
| `azure.com` | 17 |
| `fastly.net` | 15 |
| `spotify.com` | 13 |
| `hubspot.com` | 12 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `d28k9nkt2spnp.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `ssc-prod-collector-lb-2088113435.eu-north-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `sentry-antitrack-lb-1457212079.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `tracking-113729105.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d3icekm41k795y.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2t47qpr8mdhkz.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `instaread-ads.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `au.tv.global.mi.com` | `mi.com` | subdomain | hagezi_pro |
| `d16u4nxze4xw1c.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `djr4k68f8n55o.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `hd.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro |
| `d24n15hnbwhuhn.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d31bfnnwekbny6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `dic9vgwbkxd8r.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `dnht95ajef6hr.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `debojuagug1sf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `hesads.akamaized.net` | `akamaized.net` | subdomain | hagezi_pro |
| `api.miui.security.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro |
| `d27qffx6rqb3qm.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `gci-matomo-1676109296.eu-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `matomo-production-834484264.us-east-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `vn-miuilog.sms.intl.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro |
| `crash.steampowered.com` | `steampowered.com` | subdomain | hagezi_pro |
| `news-events.apple.com` | `apple.com` | subdomain | hagezi_pro |
| `d1e51ovcxdu97v.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d21rpkgy8pahcu.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `ad-host-backup-asia.s3.ap-southeast-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `drt1fhpy4haqm.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `dpeqm8xv96fuc.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d3dq1nh1l1pzqy.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `mm.tv.global.mi.com` | `mi.com` | subdomain | hagezi_pro |
| `d2ei3pn5qbemvt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2vl0gdro49u3c.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `fr.tv.global.mi.com` | `mi.com` | subdomain | hagezi_pro |
| `crashlytics2.l.google.com` | `google.com` | subdomain | hagezi_pro |
| `d2x19ia47o8gwm.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d25dfknw9ghxs6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2allek1za3zyr.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d3t9nyds4ufoqz.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `dgaxrjj0jwpwp.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |

## everything

- Candidates: 7801
- exact popular domain: 2
- subdomain of popular: 7799
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2525 |
| `amazonaws.com` | 1850 |
| `googleapis.com` | 569 |
| `xiaomi.com` | 240 |
| `azure.com` | 231 |
| `epicgames.com` | 215 |
| `azurewebsites.net` | 185 |
| `microsoft.com` | 177 |
| `windows.com` | 120 |
| `apple.com` | 100 |
| `live.com` | 99 |
| `akamaized.net` | 89 |
| `google.com` | 76 |
| `mi.com` | 71 |
| `amazon.com` | 70 |
| `samsung.com` | 63 |
| `netlify.com` | 58 |
| `linkedin.com` | 56 |
| `facebook.com` | 49 |
| `tiktok.com` | 49 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `d3icekm41k795y.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, hagezi_ultimate |
| `graph-fallback.facebook.com` | `facebook.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `telemetry.connect.ap-southeast-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `news-events.apple.com` | `apple.com` | subdomain | adguard_dns_filter, adrules_china, hagezi_ultimate, oisd_big |
| `d21rpkgy8pahcu.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `d11awh6qzkjdxh.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `tv.app.migc.xiaomi.com` | `xiaomi.com` | subdomain | oisd_big, onehosts_xtra |
| `fr.tv.global.mi.com` | `mi.com` | subdomain | hagezi_ultimate |
| `d25dfknw9ghxs6.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `shemaroo-matomo-app-597296092.ap-south-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `data.notify.redhat.com` | `redhat.com` | subdomain | adguard_dns_filter, adrules_china |
| `snowplow-collector-v2-1063451203.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `rw-yieldmo-com-1673518954.ap-southeast-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, oisd_big, onehosts_xtra, steven_black |
| `ncgm-ios.s3-accelerate.amazonaws.com` | `amazonaws.com` | subdomain | onehosts_xtra |
| `d1lax2pddqj38d.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate, onehosts_xtra |
| `app-na3.hubspot.com` | `hubspot.com` | subdomain | onehosts_xtra |
| `d7x5nblzs94me.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate, onehosts_xtra |
| `d2db10c4rkv9vb.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `appdatas.s3.amazonaws.com` | `amazonaws.com` | subdomain | onehosts_xtra |
| `d26ynmm8jhmv6r.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `d3ujids68p6xmq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `6881221536-firmy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `dvb.pandora.xiaomi.com` | `xiaomi.com` | subdomain | adrules_china, anti_ad_china, oisd_big |
| `d3mr7y154d2qg5.cloudfront.net` | `cloudfront.net` | subdomain | abpvn, adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, onehosts_xtra, turkish_ad_hosts |
| `5253001601-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `secure.report.iss.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `syd27prdapp01-canary-opaph.netmon.azure.com` | `azure.com` | subdomain | onehosts_xtra |
| `doh20prdapp01-canary-opaph.netmon.azure.com` | `azure.com` | subdomain | onehosts_xtra |
| `d3d9pt4go32tk8.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `d8i64w6fiw7fw.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `offerit-track-lb-653047011.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `2220875948-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `metrics.np.project-elm.cbae.dev.use1a.on.epicgames.com` | `epicgames.com` | subdomain | hagezi_ultimate |
| `snowplowprdnlb-1490493263.us-east-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `d2dybwdjii0mza.cloudfront.net` | `cloudfront.net` | subdomain | onehosts_xtra |
| `snowplowanhpxzk.dgzdjs0055.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d3ej838ds58re9.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `wppagema.azurewebsites.net` | `azurewebsites.net` | subdomain | phishing_army, phishing_filter |
| `tracksp.cloudflare.com` | `cloudflare.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `bolt-prod-s3-ap-southeast-1.s3.ap-southeast-1.amazonaws.com` | `amazonaws.com` | subdomain | onehosts_xtra |

## family

- Candidates: 6029
- exact popular domain: 6
- subdomain of popular: 6023
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2728 |
| `amazonaws.com` | 1168 |
| `googleapis.com` | 496 |
| `epicgames.com` | 210 |
| `xiaomi.com` | 175 |
| `azurewebsites.net` | 137 |
| `microsoft.com` | 122 |
| `live.com` | 89 |
| `azure.com` | 67 |
| `fastly.net` | 66 |
| `mi.com` | 58 |
| `akamaized.net` | 46 |
| `tiktok.com` | 42 |
| `apple.com` | 41 |
| `amazon.com` | 40 |
| `google.com` | 40 |
| `samsung.com` | 38 |
| `linkedin.com` | 34 |
| `reddit.com` | 25 |
| `hubspot.com` | 18 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `ssc-prod-collector-lb-2088113435.eu-north-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d3icekm41k795y.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d31bfnnwekbny6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `dic9vgwbkxd8r.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `o5uzyv8w73ct1tc.s3.eu-central-1.amazonaws.com` | `amazonaws.com` | subdomain | phishing_army |
| `d3ooqmk6zzjzwp.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `telemetry.connect.ap-southeast-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `vn-miuilog.sms.intl.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro_plus |
| `news-events.apple.com` | `apple.com` | subdomain | hagezi_pro_plus |
| `d21rpkgy8pahcu.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `newupdate574573674.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | phishing_army |
| `fr.tv.global.mi.com` | `mi.com` | subdomain | hagezi_pro_plus |
| `d25dfknw9ghxs6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `shemaroo-matomo-app-597296092.ap-south-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `1182121720-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `snowplow-collector-v2-1063451203.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d2jtzjb71xckmj.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `9291014499-telefony.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `d1iylq4m38r1re.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `d7x5nblzs94me.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d2db10c4rkv9vb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d26ynmm8jhmv6r.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `dns9.quad9.net` | `quad9.net` | subdomain | hagezi_doh_vpn_bypass |
| `d3ujids68p6xmq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `6881221536-firmy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `5242929966-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `w3-reporting-nel.reddit.com` | `reddit.com` | subdomain | hagezi_pro_plus |
| `d3mr7y154d2qg5.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `heineken-tagging-server-fug9c5fmdfbfdjbv.westeurope-01.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro_plus |
| `d37sevptuztre3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `5253001601-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `d3dm9qako275qq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_nsfw |
| `mobile.events.data.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro_plus |
| `secure.report.iss.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro_plus |
| `d1rkd1d0jv6skn.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d2qf34ln5axea0.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d3d9pt4go32tk8.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `adv-fra-alb-1104471255.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `offerit-track-lb-653047011.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `2220875948-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |

## lite

- Candidates: 3198
- exact popular domain: 0
- subdomain of popular: 3198
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 1985 |
| `amazonaws.com` | 578 |
| `xiaomi.com` | 70 |
| `azurewebsites.net` | 47 |
| `mi.com` | 46 |
| `samsung.com` | 40 |
| `microsoft.com` | 35 |
| `tiktok.com` | 35 |
| `apple.com` | 20 |
| `newrelic.com` | 20 |
| `akamaized.net` | 19 |
| `reddit.com` | 19 |
| `amazon.com` | 16 |
| `azure.com` | 14 |
| `fastly.net` | 14 |
| `google.com` | 14 |
| `googleapis.com` | 9 |
| `ebay.com` | 8 |
| `hubspot.com` | 8 |
| `substack.com` | 8 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `d28k9nkt2spnp.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `ssc-prod-collector-lb-2088113435.eu-north-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `tracking-113729105.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d3icekm41k795y.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2t47qpr8mdhkz.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `instaread-ads.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `au.tv.global.mi.com` | `mi.com` | subdomain | hagezi_normal |
| `d16u4nxze4xw1c.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `djr4k68f8n55o.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `hd.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_normal |
| `d24n15hnbwhuhn.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d31bfnnwekbny6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `dic9vgwbkxd8r.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `dnht95ajef6hr.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `debojuagug1sf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `api.miui.security.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_normal |
| `d27qffx6rqb3qm.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `mobile-collector-origin-nrlb.newrelic.com` | `newrelic.com` | subdomain | hagezi_normal |
| `gci-matomo-1676109296.eu-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `matomo-production-834484264.us-east-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d1e51ovcxdu97v.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d21rpkgy8pahcu.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `ad-host-backup-asia.s3.ap-southeast-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `drt1fhpy4haqm.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `dpeqm8xv96fuc.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d3dq1nh1l1pzqy.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `mm.tv.global.mi.com` | `mi.com` | subdomain | hagezi_normal |
| `d2ei3pn5qbemvt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2vl0gdro49u3c.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `fr.tv.global.mi.com` | `mi.com` | subdomain | hagezi_normal |
| `d2x19ia47o8gwm.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d25dfknw9ghxs6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2allek1za3zyr.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d3t9nyds4ufoqz.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `dgaxrjj0jwpwp.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1hh76tqcottqz.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `shemaroo-matomo-app-597296092.ap-south-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `dnxlgencstz4.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `ad.rus.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_normal |
| `graffiti-tags.apple.com` | `apple.com` | subdomain | hagezi_normal |

## pro

- Candidates: 4601
- exact popular domain: 2
- subdomain of popular: 4599
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2115 |
| `amazonaws.com` | 929 |
| `epicgames.com` | 210 |
| `xiaomi.com` | 175 |
| `azurewebsites.net` | 129 |
| `microsoft.com` | 121 |
| `live.com` | 89 |
| `azure.com` | 64 |
| `mi.com` | 58 |
| `googleapis.com` | 48 |
| `akamaized.net` | 45 |
| `tiktok.com` | 42 |
| `amazon.com` | 39 |
| `apple.com` | 39 |
| `google.com` | 37 |
| `samsung.com` | 37 |
| `linkedin.com` | 34 |
| `reddit.com` | 24 |
| `fastly.net` | 21 |
| `hubspot.com` | 18 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `d28k9nkt2spnp.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `ssc-prod-collector-lb-2088113435.eu-north-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `sentry-antitrack-lb-1457212079.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `tracking-113729105.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d3icekm41k795y.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `app-augusta-telemetry.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro_plus |
| `d2t47qpr8mdhkz.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `instaread-ads.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `au.tv.global.mi.com` | `mi.com` | subdomain | hagezi_pro_plus |
| `d16u4nxze4xw1c.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `djr4k68f8n55o.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `hd.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro_plus |
| `d24n15hnbwhuhn.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `metrics.hinp.project227.cbae.dev.use1a.on.epicgames.com` | `epicgames.com` | subdomain | hagezi_pro_plus |
| `d31bfnnwekbny6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `dic9vgwbkxd8r.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `dnht95ajef6hr.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `debojuagug1sf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `hesads.akamaized.net` | `akamaized.net` | subdomain | hagezi_pro_plus |
| `api.miui.security.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro_plus |
| `d27qffx6rqb3qm.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `gci-matomo-1676109296.eu-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `matomo-production-834484264.us-east-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `telemetry.connect.ap-southeast-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `vn-miuilog.sms.intl.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro_plus |
| `crash.steampowered.com` | `steampowered.com` | subdomain | hagezi_pro_plus |
| `news-events.apple.com` | `apple.com` | subdomain | hagezi_pro_plus |
| `d1e51ovcxdu97v.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d21rpkgy8pahcu.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `ad-host-backup-asia.s3.ap-southeast-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `drt1fhpy4haqm.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `adn-hosted.s3.eu-west-3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `dpeqm8xv96fuc.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d3dq1nh1l1pzqy.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `webinsight.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `mm.tv.global.mi.com` | `mi.com` | subdomain | hagezi_pro_plus |
| `d2ei3pn5qbemvt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d2vl0gdro49u3c.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `eh-gtm-tagging-server.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro_plus |
| `fr.tv.global.mi.com` | `mi.com` | subdomain | hagezi_pro_plus |

## security

- Candidates: 1054
- exact popular domain: 0
- subdomain of popular: 1054
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `googleapis.com` | 448 |
| `amazonaws.com` | 382 |
| `cloudfront.net` | 178 |
| `azurewebsites.net` | 17 |
| `substack.com` | 8 |
| `zendesk.com` | 6 |
| `slack.com` | 5 |
| `azure.com` | 4 |
| `tumblr.com` | 2 |
| `auth0.com` | 1 |
| `fastly.net` | 1 |
| `gstatic.com` | 1 |
| `sentry.io` | 1 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `o5uzyv8w73ct1tc.s3.eu-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `breaknlinks.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `newupdate574573674.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `1182121720-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `9291014499-telefony.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `6881221536-firmy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `5242929966-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `5253001601-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `2220875948-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `wppagema.azurewebsites.net` | `azurewebsites.net` | subdomain | phishing_army, phishing_filter |
| `yoke-merge-lupine.s3.us-west-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army, phishing_filter |
| `dtioykqj1u8de.cloudfront.net` | `cloudfront.net` | subdomain | ublock_badware |
| `8883141920-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d2gknh8igcfman.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `5992943901-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `6881221536-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `6312572844-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `amzn-s3-glmrenvjbdkv.s3.ap-southeast-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `verification-810114-c8de270e.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `d373n2hi69hqg3.cloudfront.net` | `cloudfront.net` | subdomain | dandelion_antimalware, hagezi_tif |
| `dv25cfe4fmu5k.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `amaznroundcubeeconfiguration.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `pandorabackup-1322908155.us-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `1133053674-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `6842441133-rejestr.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `1182075954-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `1182270532-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `servicesloggermobi.azurewebsites.net` | `azurewebsites.net` | subdomain | stalkerware |
| `d2udnv0db82ddx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `webmail-revalidate795398384.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `roundcubewebmailupgrade77435.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `s0-9-002-1.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `yynjz9c10zwtalv6harp.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `digitalgrowthlabs-qn40suvs.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `7722292464-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `swiftrecruiters.slack.com` | `slack.com` | subdomain | hagezi_tif |
| `d15mawx0xveem1.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `6842261046-biura.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `1-0-001.s3.eu-north-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `tajgx3wulxxhf14lzhqu.s3.eu-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |

## ultimate

- Candidates: 6115
- exact popular domain: 2
- subdomain of popular: 6113
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2319 |
| `amazonaws.com` | 1512 |
| `googleapis.com` | 553 |
| `epicgames.com` | 212 |
| `xiaomi.com` | 175 |
| `azurewebsites.net` | 162 |
| `microsoft.com` | 96 |
| `live.com` | 93 |
| `apple.com` | 66 |
| `azure.com` | 64 |
| `mi.com` | 60 |
| `akamaized.net` | 59 |
| `google.com` | 48 |
| `amazon.com` | 47 |
| `linkedin.com` | 47 |
| `tiktok.com` | 44 |
| `samsung.com` | 37 |
| `fastly.net` | 26 |
| `hubspot.com` | 26 |
| `reddit.com` | 25 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `d3icekm41k795y.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `graph-fallback.facebook.com` | `facebook.com` | subdomain | hagezi_ultimate |
| `d31bfnnwekbny6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `dic9vgwbkxd8r.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `o5uzyv8w73ct1tc.s3.eu-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `breaknlinks.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `telemetry.connect.ap-southeast-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `vn-miuilog.sms.intl.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate |
| `news-events.apple.com` | `apple.com` | subdomain | hagezi_ultimate |
| `d21rpkgy8pahcu.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d11awh6qzkjdxh.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `newupdate574573674.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `fr.tv.global.mi.com` | `mi.com` | subdomain | hagezi_ultimate |
| `d3fdp2ho8z9fyl.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d25dfknw9ghxs6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `shemaroo-matomo-app-597296092.ap-south-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `1182121720-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `snowplow-collector-v2-1063451203.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `rw-yieldmo-com-1673518954.ap-southeast-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d2jtzjb71xckmj.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `9291014499-telefony.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d1lax2pddqj38d.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d7x5nblzs94me.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d2db10c4rkv9vb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d26ynmm8jhmv6r.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d3ujids68p6xmq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `6881221536-firmy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `5242929966-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `w3-reporting-nel.reddit.com` | `reddit.com` | subdomain | hagezi_ultimate |
| `d3mr7y154d2qg5.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `heineken-tagging-server-fug9c5fmdfbfdjbv.westeurope-01.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_ultimate |
| `d37sevptuztre3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `5253001601-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `secure.report.iss.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate |
| `d1rkd1d0jv6skn.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d2qf34ln5axea0.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d3d9pt4go32tk8.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d8i64w6fiw7fw.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `adv-fra-alb-1104471255.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `offerit-track-lb-653047011.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |

