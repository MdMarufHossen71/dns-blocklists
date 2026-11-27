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

- Candidates: 3879
- exact popular domain: 2
- subdomain of popular: 3877
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2001 |
| `amazonaws.com` | 740 |
| `xiaomi.com` | 210 |
| `microsoft.com` | 98 |
| `live.com` | 84 |
| `azurewebsites.net` | 60 |
| `mi.com` | 58 |
| `akamaized.net` | 37 |
| `samsung.com` | 37 |
| `amazon.com` | 36 |
| `apple.com` | 36 |
| `tiktok.com` | 36 |
| `googleapis.com` | 35 |
| `google.com` | 29 |
| `linkedin.com` | 26 |
| `netflix.com` | 22 |
| `reddit.com` | 21 |
| `azure.com` | 18 |
| `fastly.net` | 17 |
| `datadoghq.com` | 12 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `d13jhr4vol1304.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d1rnknz34k1ko0.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `tempo-client-metric-prod.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `dtakdb1z5gq7e.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d1tprjo2w7krrh.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d396osuty6rfec.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `acfeedbackws.icloud.com` | `icloud.com` | subdomain | hagezi_pro |
| `dilvyi2h98h1q.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `dcniko1cv0rz.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2p3vqj5z5rdwv.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `w3-reporting.reddit.com` | `reddit.com` | subdomain | hagezi_pro |
| `d3mcf0n3hvvfk4.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `ad-interactions-prod-lb-1098649440.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d27gtglsu4f4y2.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `filamentapp.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `vn-pdn-beta-eu-west-1-media-metrics.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d10wfab8zt419p.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `dpirwgljl6cjp.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `collector.github.com` | `github.com` | subdomain | hagezi_pro |
| `server-13-225-78-30.fra2.r.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d3uvwl4wtkgzo1.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d3plnp2f9sfye5.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `lf0-ad-ba-private-sg.tiktok.com` | `tiktok.com` | subdomain | hagezi_pro |
| `d3rmeear8e0ybo.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `exodus-wallet.global.ssl.fastly.net` | `fastly.net` | subdomain | phishing_filter |
| `static-doubleclick-net.l.google.com` | `google.com` | subdomain | hagezi_pro |
| `d28s7kbgrs6h2f.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `redirect.pandora.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro |
| `d2keeghmxuwkh3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `cr.tv.global.mi.com` | `mi.com` | subdomain | hagezi_pro |
| `access-authority-2faa9bb814.s3.eu-north-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `rddiagnostics-g-mx-r0.wvd.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro |
| `d2r2yqcp8sshc6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2g4rjb98r20op.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `mvchallenges.s3-website-eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `bernabenicole.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `k8s-umami-umaminex-06896a3d77-1894516666.ap-northeast-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `getkmspico.medium.com` | `medium.com` | subdomain | hagezi_pro |
| `d38rrxgee6j9l3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d1ev866ubw90c6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |

## everything

- Candidates: 8037
- exact popular domain: 2
- subdomain of popular: 8035
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2580 |
| `amazonaws.com` | 1949 |
| `googleapis.com` | 565 |
| `xiaomi.com` | 272 |
| `azure.com` | 234 |
| `epicgames.com` | 213 |
| `azurewebsites.net` | 192 |
| `microsoft.com` | 178 |
| `windows.com` | 120 |
| `apple.com` | 101 |
| `live.com` | 99 |
| `akamaized.net` | 88 |
| `google.com` | 76 |
| `mi.com` | 71 |
| `amazon.com` | 69 |
| `samsung.com` | 63 |
| `netlify.com` | 58 |
| `linkedin.com` | 56 |
| `facebook.com` | 49 |
| `tiktok.com` | 48 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `gmt-service-lb-tagging-2056181623.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `app-na2.hubspot.com` | `hubspot.com` | subdomain | onehosts_xtra |
| `images.b2bmkt.samsung.com` | `samsung.com` | subdomain | adrules_china, anti_ad_china |
| `tracking.ib.transaction.walmart.com` | `walmart.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `edmarketing.apple.com` | `apple.com` | subdomain | onehosts_xtra |
| `server-13-225-78-30.fra2.r.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `9930499441-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `redirect.pandora.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `affiliate-id.tiktok.com` | `tiktok.com` | subdomain | onehosts_xtra |
| `data.notify.redhat.com` | `redhat.com` | subdomain | adguard_dns_filter, adrules_china |
| `cdata-driver-telemetry.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_ultimate, onehosts_xtra |
| `metrics.np.globalject-sideswipe.cbae.dev.use1a.on.epicgames.com` | `epicgames.com` | subdomain | hagezi_ultimate |
| `bn4sch101121709.wns.windows.com` | `windows.com` | subdomain | adrules_china, anti_ad_china |
| `email.checkr-mail.doordash.com` | `doordash.com` | subdomain | onehosts_xtra |
| `metrics.target.com` | `target.com` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, onehosts_xtra, steven_black |
| `image.cdn.mvideo.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate, oisd_big |
| `d3svxlu1oafo86.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate, oisd_big, onehosts_xtra |
| `4660389650-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `kr-api.mcsvc.samsung.com` | `samsung.com` | subdomain | onehosts_xtra |
| `6112600197-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `lp.americas.business.samsung.com` | `samsung.com` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, onehosts_xtra |
| `array519.prod.do.dsp.mp.microsoft.com` | `microsoft.com` | subdomain | onehosts_xtra |
| `d3l4qa0kmel7is.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `hk2sch130021526.wns.windows.com` | `windows.com` | subdomain | adrules_china, anti_ad_china |
| `aviary.amazon.com` | `amazon.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `sdkconfig.india.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate |
| `xadx.file.market.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate |
| `d3pob6t6w1ul0e.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, oisd_big, shadowwhisperer_malware |
| `prdg-prod-usw2-creatives-assets.s3.us-west-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `zerossl.crt.sectigo.com` | `sectigo.com` | subdomain | onehosts_xtra |
| `dfqcp2awt0947.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_tif, hagezi_ultimate, oisd_big, onehosts_xtra, shadowwhisperer_malware |
| `d19ptbnuzhibkh.cloudfront.net` | `cloudfront.net` | subdomain | abpvn, adrules_china, hagezi_ultimate |
| `event.api.sp-int.km.playstation.net` | `playstation.net` | subdomain | hagezi_ultimate |
| `snowplow-collector-lb-756545761.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `collector.doordash.com` | `doordash.com` | subdomain | steven_black |
| `vs7logn-4q2f6u4mexz8.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, oisd_big, phishing_army |
| `d5ou3dytze6uf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `dwr3zytn850g.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_tif, hagezi_ultimate, oisd_big, onehosts_xtra, shadowwhisperer_malware |
| `anon-stats.eff.org` | `eff.org` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `peso-1422535133.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | onehosts_xtra |

## lite

- Candidates: 3251
- exact popular domain: 0
- subdomain of popular: 3251
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 1983 |
| `amazonaws.com` | 587 |
| `xiaomi.com` | 70 |
| `mi.com` | 47 |
| `azurewebsites.net` | 45 |
| `samsung.com` | 40 |
| `microsoft.com` | 39 |
| `tiktok.com` | 35 |
| `akamaized.net` | 30 |
| `apple.com` | 20 |
| `newrelic.com` | 20 |
| `reddit.com` | 19 |
| `netflix.com` | 18 |
| `amazon.com` | 17 |
| `azure.com` | 17 |
| `fastly.net` | 15 |
| `google.com` | 14 |
| `datadoghq.com` | 9 |
| `googleapis.com` | 9 |
| `ebay.com` | 8 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `d13jhr4vol1304.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1rnknz34k1ko0.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `tempo-client-metric-prod.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `dtakdb1z5gq7e.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1tprjo2w7krrh.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d396osuty6rfec.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `dilvyi2h98h1q.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `dcniko1cv0rz.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2p3vqj5z5rdwv.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `w3-reporting.reddit.com` | `reddit.com` | subdomain | hagezi_normal |
| `d3mcf0n3hvvfk4.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `ad-interactions-prod-lb-1098649440.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d27gtglsu4f4y2.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `vn-pdn-beta-eu-west-1-media-metrics.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d10wfab8zt419p.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `dpirwgljl6cjp.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `collector.github.com` | `github.com` | subdomain | hagezi_normal |
| `d3uvwl4wtkgzo1.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d3plnp2f9sfye5.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d3rmeear8e0ybo.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `static-doubleclick-net.l.google.com` | `google.com` | subdomain | hagezi_normal |
| `d28s7kbgrs6h2f.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `redirect.pandora.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_normal |
| `d2keeghmxuwkh3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `cr.tv.global.mi.com` | `mi.com` | subdomain | hagezi_normal |
| `access-authority-2faa9bb814.s3.eu-north-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `rddiagnostics-g-mx-r0.wvd.microsoft.com` | `microsoft.com` | subdomain | hagezi_normal |
| `d2r2yqcp8sshc6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2g4rjb98r20op.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `mvchallenges.s3-website-eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `bernabenicole.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `k8s-umami-umaminex-06896a3d77-1894516666.ap-northeast-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `getkmspico.medium.com` | `medium.com` | subdomain | hagezi_normal |
| `d38rrxgee6j9l3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1ev866ubw90c6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2od2b2huvmzuj.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1qmrxg9gbf226.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `dh8azcl753e1e.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d32r49xyei4vz6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d3svxlu1oafo86.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |

## pro

- Candidates: 4743
- exact popular domain: 2
- subdomain of popular: 4741
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2128 |
| `amazonaws.com` | 988 |
| `xiaomi.com` | 209 |
| `epicgames.com` | 208 |
| `azurewebsites.net` | 131 |
| `microsoft.com` | 120 |
| `live.com` | 89 |
| `azure.com` | 67 |
| `mi.com` | 58 |
| `googleapis.com` | 50 |
| `akamaized.net` | 46 |
| `tiktok.com` | 41 |
| `amazon.com` | 40 |
| `google.com` | 39 |
| `apple.com` | 38 |
| `samsung.com` | 37 |
| `linkedin.com` | 34 |
| `reddit.com` | 25 |
| `fastly.net` | 23 |
| `netflix.com` | 23 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `gmt-service-lb-tagging-2056181623.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d13jhr4vol1304.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `d1rnknz34k1ko0.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `tempo-client-metric-prod.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `dtakdb1z5gq7e.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1tprjo2w7krrh.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `metrics.np.economy-public-api.cbae.dev.use1a.on.epicgames.com` | `epicgames.com` | subdomain | hagezi_pro_plus |
| `d396osuty6rfec.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `acfeedbackws.icloud.com` | `icloud.com` | subdomain | hagezi_pro_plus |
| `dilvyi2h98h1q.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `dsfhsdhd456hd654ghdgdfgh.s3.amazonaws.com` | `amazonaws.com` | subdomain | shadowwhisperer_malware |
| `dcniko1cv0rz.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d3pqayu4fds1ps.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d2p3vqj5z5rdwv.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `w3-reporting.reddit.com` | `reddit.com` | subdomain | hagezi_pro_plus |
| `d3mcf0n3hvvfk4.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `ad-interactions-prod-lb-1098649440.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d27gtglsu4f4y2.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `servicing.business.hsbc.com` | `hsbc.com` | subdomain | hagezi_pro_plus |
| `lms-split.roblox.com` | `roblox.com` | subdomain | hagezi_pro_plus |
| `filamentapp.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `vn-pdn-beta-eu-west-1-media-metrics.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d10wfab8zt419p.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `dpirwgljl6cjp.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `collector.github.com` | `github.com` | subdomain | hagezi_pro_plus |
| `server-13-225-78-30.fra2.r.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d3uvwl4wtkgzo1.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d3plnp2f9sfye5.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `fa-gl-all-gtm-taggingserver-e1-prd-wa.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro_plus |
| `lf0-ad-ba-private-sg.tiktok.com` | `tiktok.com` | subdomain | hagezi_pro_plus |
| `d3rmeear8e0ybo.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `exodus-wallet.global.ssl.fastly.net` | `fastly.net` | subdomain | phishing_filter |
| `static-doubleclick-net.l.google.com` | `google.com` | subdomain | hagezi_pro_plus |
| `d28s7kbgrs6h2f.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `redirect.pandora.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro_plus |
| `d2keeghmxuwkh3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `cr.tv.global.mi.com` | `mi.com` | subdomain | hagezi_pro_plus |
| `tunwalai-analytic-linux.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro_plus |
| `access-authority-2faa9bb814.s3.eu-north-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `rddiagnostics-g-mx-r0.wvd.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro_plus |

## security

- Candidates: 2275
- exact popular domain: 0
- subdomain of popular: 2275
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 1380 |
| `googleapis.com` | 444 |
| `amazonaws.com` | 400 |
| `azurewebsites.net` | 18 |
| `substack.com` | 8 |
| `slack.com` | 5 |
| `zendesk.com` | 5 |
| `azure.com` | 4 |
| `okta.com` | 2 |
| `tumblr.com` | 2 |
| `akamaized.net` | 1 |
| `auth0.com` | 1 |
| `fastly.net` | 1 |
| `gstatic.com` | 1 |
| `linode.com` | 1 |
| `sentry.io` | 1 |
| `spotify.com` | 1 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `d396osuty6rfec.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `dilvyi2h98h1q.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `9930499441-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `8991213898-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `access-authority-2faa9bb814.s3.eu-north-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `4660389650-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `6112600197-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `d3l4qa0kmel7is.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `5372585531-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `d3pob6t6w1ul0e.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `1182121720-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `dfqcp2awt0947.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `vs7logn-4q2f6u4mexz8.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `d5ou3dytze6uf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `d2rsvcm1r8uvmf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `dwr3zytn850g.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d3oq85vya4e39p.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d2wl3qmk54t3ha.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `1132945666-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `roundcube-update253736.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | phishing_army |
| `d2sp5g360gsxjh.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `z9ckwycnhdwj.s3-website-us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | phishing_army |
| `d11lt3e1lizkg0.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `usps-vmts.azurewebsites.net` | `azurewebsites.net` | subdomain | phishing_army |
| `d4bx2if8xmi89.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `dfidhqoaunepq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `fazpowerdenet.tumblr.com` | `tumblr.com` | subdomain | scamblocklist |
| `dydjjnnjg7jeb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `cae8pwvkdvz9lysyfx2j.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `u3dga4m5s2jl56m43f-r.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `d2i4wzwe8j1np9.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `8992909857-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `d188elxamt3utn.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `dv8v1cvc98vkm.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `verifyy-account-887855-0201bb8f.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `obx9oo5ehhsv3jj.s3-website-us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `d3vsc1wu2k3z85.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `dv7t7qyvgyrt5.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `dmdigbrzjbmso.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d1dli2tyorled9.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |

## ultimate

- Candidates: 6374
- exact popular domain: 2
- subdomain of popular: 6372
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2396 |
| `amazonaws.com` | 1617 |
| `googleapis.com` | 549 |
| `epicgames.com` | 210 |
| `xiaomi.com` | 209 |
| `azurewebsites.net` | 168 |
| `microsoft.com` | 97 |
| `live.com` | 93 |
| `apple.com` | 67 |
| `azure.com` | 67 |
| `mi.com` | 60 |
| `akamaized.net` | 58 |
| `google.com` | 49 |
| `amazon.com` | 47 |
| `linkedin.com` | 47 |
| `tiktok.com` | 43 |
| `samsung.com` | 37 |
| `fastly.net` | 27 |
| `hubspot.com` | 26 |
| `reddit.com` | 26 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `gmt-service-lb-tagging-2056181623.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d1tprjo2w7krrh.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d396osuty6rfec.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `dilvyi2h98h1q.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `rtb-us-lor1.linkedin.com` | `linkedin.com` | subdomain | hagezi_ultimate |
| `d3mcf0n3hvvfk4.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `collector-lb-229737671.us-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `tracking.ib.transaction.walmart.com` | `walmart.com` | subdomain | hagezi_ultimate |
| `server-13-225-78-30.fra2.r.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `lf0-ad-ba-private-sg.tiktok.com` | `tiktok.com` | subdomain | hagezi_ultimate |
| `9930499441-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `redirect.pandora.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate |
| `cloudtrail-logs-484907500245.s3.eu-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `8991213898-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `tunwalai-analytic-linux.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_ultimate |
| `access-authority-2faa9bb814.s3.eu-north-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, hagezi_ultimate |
| `cdata-driver-telemetry.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_ultimate |
| `metrics.np.globalject-sideswipe.cbae.dev.use1a.on.epicgames.com` | `epicgames.com` | subdomain | hagezi_ultimate |
| `mvchallenges.s3-website-eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `image.cdn.mvideo.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate |
| `d3svxlu1oafo86.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `4660389650-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `segment.digitalocean.com` | `digitalocean.com` | subdomain | hagezi_ultimate |
| `6112600197-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `us1-excel-telemetry.officeapps.live.com` | `live.com` | subdomain | hagezi_ultimate |
| `vn-adtech-prod-us-east-1-content-metadata.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `lp.americas.business.samsung.com` | `samsung.com` | subdomain | hagezi_ultimate |
| `d3l4qa0kmel7is.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `content-partnersbadge-pa.googleapis.com` | `googleapis.com` | subdomain | hagezi_ultimate |
| `aviary.amazon.com` | `amazon.com` | subdomain | hagezi_ultimate |
| `5372585531-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `sdkconfig.india.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate |
| `xadx.file.market.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate |
| `d3pob6t6w1ul0e.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `prdg-prod-usw2-creatives-assets.s3.us-west-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `1182121720-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `aws-cloudtrail-logs-603132957376-98872be4.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d3lwdybbvxc4v9.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `dfqcp2awt0947.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `d19ptbnuzhibkh.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |

