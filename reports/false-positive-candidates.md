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

- Candidates: 3753
- exact popular domain: 2
- subdomain of popular: 3751
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2000 |
| `amazonaws.com` | 686 |
| `xiaomi.com` | 176 |
| `microsoft.com` | 98 |
| `live.com` | 88 |
| `azurewebsites.net` | 62 |
| `mi.com` | 57 |
| `apple.com` | 37 |
| `samsung.com` | 37 |
| `tiktok.com` | 36 |
| `amazon.com` | 35 |
| `googleapis.com` | 35 |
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
| `d1czd1q73kbu32.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2ip7iv1l4ergv.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d1n3aexzs37q4s.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `alb-nlb-to-alb-analytics-prd-781942726.eu-south-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d192r5l88wrng7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d3banl4fzuxsjl.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d1afet533lf7zs.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `pagead.l.google.com` | `google.com` | subdomain | hagezi_pro |
| `d4ebx5h0p80bx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2qqc8ssywi4j6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `matomo-dusk-prod-alb-2018021303.eu-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `vn-adtech-beta-us-east-1-tap-automation.s3.ap-northeast-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `sgp-api.xmpush.global.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro |
| `crashlytics2.l.google.com` | `google.com` | subdomain | hagezi_pro |
| `ads.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro |
| `djvby0s5wa7p7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `ads-dev.pinterest.com` | `pinterest.com` | subdomain | hagezi_pro |
| `analytics-i18n.tiktok.com` | `tiktok.com` | subdomain | hagezi_pro |
| `errors.stripe.com` | `stripe.com` | subdomain | hagezi_pro |
| `euc-word-telemetry.officeapps.live.com` | `live.com` | subdomain | hagezi_pro |
| `securemvt.apple.com` | `apple.com` | subdomain | hagezi_pro |
| `xp2023-pix.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d199kwgcer5a6q.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d31qbv1cthcecs.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `api.hybrid.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro |
| `d24lwiav9pbaw7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d3591q3cwzbtxd.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d3hnq31zdoi8ks.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `ad-host-backup-europe.s3.eu-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `dmdigbrzjbmso.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d41j1hzuhqg2.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d3c8j8snkzfr1n.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d263ut03kf37wj.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2yzlvmgs67bxt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `ad-ops-assets.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d3bsbtr7gp443k.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d10lpgp6xz60nq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d1bioqbsunwnrb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `matomo-loadb-dd6aekl6it3a-1364204924.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `mx-miuilog.sms.intl.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro |

## everything

- Candidates: 7611
- exact popular domain: 2
- subdomain of popular: 7609
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2532 |
| `amazonaws.com` | 1851 |
| `googleapis.com` | 569 |
| `xiaomi.com` | 240 |
| `azure.com` | 231 |
| `azurewebsites.net` | 185 |
| `microsoft.com` | 178 |
| `windows.com` | 120 |
| `apple.com` | 99 |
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
| `americanexpress.com` | 46 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `d2vpe5holfgxc9.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `roundcube-update253736.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, oisd_big, phishing_army |
| `sgp-api.xmpush.global.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate |
| `pushd-ios-logs.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `securemvt.apple.com` | `apple.com` | subdomain | adguard_dns_filter, adrules_china, hagezi_ultimate, onehosts_xtra |
| `1133050440-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `mangler4.generals.ea.com` | `ea.com` | subdomain | adrules_china, steven_black |
| `d199kwgcer5a6q.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `dmdigbrzjbmso.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate, oisd_big |
| `d3c8j8snkzfr1n.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra, turkish_ad_hosts |
| `pnq20prdapp01-canary-opaph.netmon.azure.com` | `azure.com` | subdomain | onehosts_xtra |
| `matomo-loadb-dd6aekl6it3a-1364204924.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `pl-foodango-prd-main-2049787397.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d34mus83rrufza.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, onehosts_xtra, shadowwhisperer_malware |
| `c4-ads-creative-prod.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `rnd-cbgpas01.huawei.com` | `huawei.com` | subdomain | hagezi_ultimate |
| `di028lywwye7s.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `cloudgame-logs-issue-prd-or.s3.us-west-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `da3uf5ucdz00u.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big |
| `dq06u9lt5akr2.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `sp-collector-lb-1064368878.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `demkc32bq01ah.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, hagezi_ultimate, oisd_big |
| `geoplaces.apple.com` | `apple.com` | subdomain | onehosts_xtra |
| `afd.l.google.com` | `google.com` | subdomain | abpvn, adrules_china, anti_ad_china |
| `argus-track-production-alb-1163396109.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `k8s-kongow-monitorp-e03b5a49ad-1517292392.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | onehosts_xtra |
| `adexchange.googleapis.com` | `googleapis.com` | subdomain | hagezi_ultimate |
| `tfsg789psuhrggbpk167.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, oisd_big, phishing_army |
| `events.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `mediatakeout.s3.amazonaws.com` | `amazonaws.com` | subdomain | oisd_big |
| `ithub.global.ssl.fastly.net` | `fastly.net` | subdomain | hagezi_ultimate, onehosts_xtra |
| `bristol-beacon-assets.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `sdkconfig.ad.rus.xiaomi.com` | `xiaomi.com` | subdomain | abpvn |
| `rum.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `d2kd9y1bp4zc6.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `d3vw74hiy9xqtm.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `d5i9o0tpq9sa1.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, hagezi_ultimate, onehosts_xtra |
| `8862768766-miejsca.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `5512549275-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `df09rp0cm6rp6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |

## family

- Candidates: 5835
- exact popular domain: 6
- subdomain of popular: 5829
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2730 |
| `amazonaws.com` | 1162 |
| `googleapis.com` | 496 |
| `xiaomi.com` | 175 |
| `azurewebsites.net` | 139 |
| `microsoft.com` | 122 |
| `live.com` | 89 |
| `azure.com` | 67 |
| `fastly.net` | 67 |
| `mi.com` | 58 |
| `akamaized.net` | 46 |
| `tiktok.com` | 42 |
| `amazon.com` | 41 |
| `apple.com` | 41 |
| `google.com` | 40 |
| `samsung.com` | 38 |
| `linkedin.com` | 34 |
| `reddit.com` | 26 |
| `hubspot.com` | 18 |
| `epicgames.com` | 15 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `pixel-p2.s3.eu-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `roundcube-update253736.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | phishing_army |
| `sgp-api.xmpush.global.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro_plus |
| `polaris-prod-webtag-123361413.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `securemvt.apple.com` | `apple.com` | subdomain | hagezi_pro_plus |
| `1133050440-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `d199kwgcer5a6q.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `dmdigbrzjbmso.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d3c8j8snkzfr1n.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d17r09u85jydn7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_nsfw |
| `matomo-loadb-dd6aekl6it3a-1364204924.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d1ymdb2ohwfdof.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `d2o03z2xnyxlz5.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `pl-foodango-prd-main-2049787397.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d34mus83rrufza.cloudfront.net` | `cloudfront.net` | subdomain | shadowwhisperer_malware |
| `mistat.intl.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro_plus |
| `c4-ads-creative-prod.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `dh0c1bz67fuho.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `rnd-cbgpas01.huawei.com` | `huawei.com` | subdomain | hagezi_pro_plus |
| `images.marketing.box.com` | `box.com` | subdomain | hagezi_pro_plus |
| `device-metrics-us.amazon.com` | `amazon.com` | subdomain | hagezi_pro_plus |
| `di028lywwye7s.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `da3uf5ucdz00u.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `dq06u9lt5akr2.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1xivydscggob7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1dh1ip0i1pv81.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `sp-collector-lb-1064368878.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `brc-visio-telemetry.officeapps.live.com` | `live.com` | subdomain | hagezi_pro_plus |
| `log.pinterest.com` | `pinterest.com` | subdomain | hagezi_pro_plus, peter_lowe |
| `ascendeum-hb.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d1fhe58q16i3z8.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `demkc32bq01ah.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d2vorijeeka2cf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d13qwbj37sfx89.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `chichlive.tumblr.com` | `tumblr.com` | subdomain | steven_black_porn |
| `speee-ad.akamaized.net` | `akamaized.net` | subdomain | hagezi_pro_plus |
| `adexchange.googleapis.com` | `googleapis.com` | subdomain | hagezi_pro_plus |
| `d8k8yw18dq88h.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d2rd7z2m36o6ty.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `sgtm-apac.hubspot.com` | `hubspot.com` | subdomain | hagezi_pro_plus |

## lite

- Candidates: 3203
- exact popular domain: 0
- subdomain of popular: 3203
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 1987 |
| `amazonaws.com` | 578 |
| `xiaomi.com` | 71 |
| `mi.com` | 49 |
| `azurewebsites.net` | 47 |
| `samsung.com` | 40 |
| `microsoft.com` | 35 |
| `tiktok.com` | 35 |
| `apple.com` | 20 |
| `newrelic.com` | 20 |
| `akamaized.net` | 19 |
| `reddit.com` | 19 |
| `amazon.com` | 17 |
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
| `d1czd1q73kbu32.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2ip7iv1l4ergv.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1n3aexzs37q4s.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `alb-nlb-to-alb-analytics-prd-781942726.eu-south-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d192r5l88wrng7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d3banl4fzuxsjl.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1afet533lf7zs.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `pagead.l.google.com` | `google.com` | subdomain | hagezi_normal |
| `d4ebx5h0p80bx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2qqc8ssywi4j6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `matomo-dusk-prod-alb-2018021303.eu-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `vn-adtech-beta-us-east-1-tap-automation.s3.ap-northeast-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `ads.microsoft.com` | `microsoft.com` | subdomain | hagezi_normal |
| `djvby0s5wa7p7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `ads-dev.pinterest.com` | `pinterest.com` | subdomain | hagezi_normal |
| `analytics-i18n.tiktok.com` | `tiktok.com` | subdomain | hagezi_normal |
| `xp2023-pix.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d199kwgcer5a6q.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d31qbv1cthcecs.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `api.hybrid.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_normal |
| `d24lwiav9pbaw7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d3591q3cwzbtxd.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d3hnq31zdoi8ks.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `ad-host-backup-europe.s3.eu-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `dmdigbrzjbmso.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d41j1hzuhqg2.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d3c8j8snkzfr1n.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d263ut03kf37wj.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2yzlvmgs67bxt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `ad-ops-assets.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d3bsbtr7gp443k.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d10lpgp6xz60nq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1bioqbsunwnrb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `matomo-loadb-dd6aekl6it3a-1364204924.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `t3.market.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_normal |
| `d2o03z2xnyxlz5.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1oykxszdrgjgl.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `pl-foodango-prd-main-2049787397.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `atmel-studio-metrics.s3-website-us-west-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `c4-ads-creative-prod.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |

## pro

- Candidates: 4412
- exact popular domain: 2
- subdomain of popular: 4410
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2118 |
| `amazonaws.com` | 927 |
| `xiaomi.com` | 175 |
| `azurewebsites.net` | 130 |
| `microsoft.com` | 121 |
| `live.com` | 89 |
| `azure.com` | 64 |
| `mi.com` | 58 |
| `googleapis.com` | 49 |
| `akamaized.net` | 45 |
| `tiktok.com` | 42 |
| `amazon.com` | 40 |
| `apple.com` | 39 |
| `google.com` | 37 |
| `samsung.com` | 37 |
| `linkedin.com` | 34 |
| `reddit.com` | 25 |
| `fastly.net` | 22 |
| `hubspot.com` | 18 |
| `epicgames.com` | 15 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `d1czd1q73kbu32.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d2ip7iv1l4ergv.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1n3aexzs37q4s.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `alb-nlb-to-alb-analytics-prd-781942726.eu-south-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d192r5l88wrng7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d3banl4fzuxsjl.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `stackadaptdis.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d1afet533lf7zs.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `pagead.l.google.com` | `google.com` | subdomain | hagezi_pro_plus |
| `d4ebx5h0p80bx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `pixel-p2.s3.eu-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d2qqc8ssywi4j6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `matomo-dusk-prod-alb-2018021303.eu-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `vn-adtech-beta-us-east-1-tap-automation.s3.ap-northeast-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `sgp-api.xmpush.global.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro_plus |
| `crashlytics2.l.google.com` | `google.com` | subdomain | hagezi_pro_plus |
| `ads.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro_plus |
| `djvby0s5wa7p7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `ads-dev.pinterest.com` | `pinterest.com` | subdomain | hagezi_pro_plus |
| `dull.bankofamerica.com` | `bankofamerica.com` | subdomain | hagezi_pro_plus |
| `d2il9fvx33nb2t.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `analytics-i18n.tiktok.com` | `tiktok.com` | subdomain | hagezi_pro_plus |
| `errors.stripe.com` | `stripe.com` | subdomain | hagezi_pro_plus |
| `polaris-prod-webtag-123361413.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `euc-word-telemetry.officeapps.live.com` | `live.com` | subdomain | hagezi_pro_plus |
| `securemvt.apple.com` | `apple.com` | subdomain | hagezi_pro_plus |
| `xp2023-pix.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d199kwgcer5a6q.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d31qbv1cthcecs.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d24lwiav9pbaw7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d3591q3cwzbtxd.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d3hnq31zdoi8ks.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `corporateforms.americanexpress.com` | `americanexpress.com` | subdomain | hagezi_pro_plus |
| `ad-host-backup-europe.s3.eu-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `dmdigbrzjbmso.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d41j1hzuhqg2.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d3c8j8snkzfr1n.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d263ut03kf37wj.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `adwombat-services-470191665.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d2yzlvmgs67bxt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |

## security

- Candidates: 1069
- exact popular domain: 0
- subdomain of popular: 1069
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `googleapis.com` | 447 |
| `amazonaws.com` | 383 |
| `cloudfront.net` | 192 |
| `azurewebsites.net` | 18 |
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
| `roundcube-update253736.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `1133050440-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d34mus83rrufza.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `4hf34dkvmvmp99pzrdlo48d75r67sk.s3.eu-south-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `jnswire.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `tfsg789psuhrggbpk167.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `8862768766-miejsca.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `5512549275-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `8131613138-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `cybermicto768jubileejhsye6yt6543.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | dandelion_antimalware |
| `d1byvlfiet2h9q.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `5213174985-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d3j9d91vxmbmsx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `6381763435-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `1133125267-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `ec2-52-53-211-120.us-west-1.compute.amazonaws.com` | `amazonaws.com` | subdomain | dandelion_antimalware |
| `6762385705-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `5273128026-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `dtioykqj1u8de.cloudfront.net` | `cloudfront.net` | subdomain | ublock_badware |
| `5252793770-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `6521629979-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `r3zoen8vxvsr5mygyezm.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `d1a22i0thf0hz4.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `fk0ctu1b2l63n0.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `6020071615-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `public-redirect-1762446124993868100.s3-website-us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `9452179284-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `dgu9g3a2kzqx2.cloudfront.net` | `cloudfront.net` | subdomain | dandelion_antimalware, hagezi_tif |
| `5213852273-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `fazpowerdenet.tumblr.com` | `tumblr.com` | subdomain | scamblocklist |
| `spytrac-app1.s3.amazonaws.com` | `amazonaws.com` | subdomain | stalkerware |
| `dev-usps-learning.azurewebsites.net` | `azurewebsites.net` | subdomain | phishing_army |
| `s0-9-002-1.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `e24892610.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `d2fmogbhn5i8qg.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `6852324854-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `7390005226-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `mojouarua.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `d2ihv8ymzp14lr.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `bark-android-media.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, stalkerware |

## ultimate

- Candidates: 5935
- exact popular domain: 2
- subdomain of popular: 5933
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2333 |
| `amazonaws.com` | 1516 |
| `googleapis.com` | 553 |
| `xiaomi.com` | 175 |
| `azurewebsites.net` | 162 |
| `microsoft.com` | 97 |
| `live.com` | 93 |
| `apple.com` | 65 |
| `azure.com` | 64 |
| `mi.com` | 60 |
| `akamaized.net` | 59 |
| `amazon.com` | 47 |
| `google.com` | 47 |
| `linkedin.com` | 47 |
| `tiktok.com` | 44 |
| `samsung.com` | 37 |
| `fastly.net` | 27 |
| `hubspot.com` | 26 |
| `reddit.com` | 26 |
| `facebook.com` | 21 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `d2vpe5holfgxc9.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `pixel-p2.s3.eu-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `roundcube-update253736.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `sgp-api.xmpush.global.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate |
| `pushd-ios-logs.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `polaris-prod-webtag-123361413.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `securemvt.apple.com` | `apple.com` | subdomain | hagezi_ultimate |
| `1133050440-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d199kwgcer5a6q.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `scone-pa.googleapis.com` | `googleapis.com` | subdomain | hagezi_ultimate |
| `dmdigbrzjbmso.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d3c8j8snkzfr1n.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `z-m-graph.facebook.com` | `facebook.com` | subdomain | hagezi_ultimate |
| `matomo-loadb-dd6aekl6it3a-1364204924.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d2o03z2xnyxlz5.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `pl-foodango-prd-main-2049787397.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d34mus83rrufza.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `mistat.intl.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate |
| `c4-ads-creative-prod.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `dh0c1bz67fuho.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `rnd-cbgpas01.huawei.com` | `huawei.com` | subdomain | hagezi_ultimate |
| `4hf34dkvmvmp99pzrdlo48d75r67sk.s3.eu-south-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `images.marketing.box.com` | `box.com` | subdomain | hagezi_ultimate |
| `device-metrics-us.amazon.com` | `amazon.com` | subdomain | hagezi_ultimate |
| `di028lywwye7s.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `cloudgame-logs-issue-prd-or.s3.us-west-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `da3uf5ucdz00u.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `dq06u9lt5akr2.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d1xivydscggob7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d1dh1ip0i1pv81.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `jnswire.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `sp-collector-lb-1064368878.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `brc-visio-telemetry.officeapps.live.com` | `live.com` | subdomain | hagezi_ultimate |
| `log.pinterest.com` | `pinterest.com` | subdomain | hagezi_ultimate |
| `ascendeum-hb.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `demkc32bq01ah.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d2vorijeeka2cf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d13qwbj37sfx89.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `speee-ad.akamaized.net` | `akamaized.net` | subdomain | hagezi_ultimate |
| `argus-track-production-alb-1163396109.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |

