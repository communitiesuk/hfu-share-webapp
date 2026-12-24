# Changelog

## [2.38.1](https://github.com/communitiesuk/hfu-share-webapp/compare/2.38.0...2.38.1) (2026-12-24)


### Bug Fixes

* update alpine to 3.25 to vix various findings from wiz ([#420](https://github.com/communitiesuk/hfu-share-webapp/issues/420)) ([f10ccfd](https://github.com/communitiesuk/hfu-share-webapp/commit/f10ccfd490d668072063f8f8106b5fc5c27c202a))

## [2.38.0](https://github.com/communitiesuk/hfu-share-webapp/compare/2.37.0...2.38.0) (2026-12-16)


### Features

* HFURB-4423 add admin action which will update the title for ARs which have stagnant data ([#401](https://github.com/communitiesuk/hfu-share-webapp/issues/401)) ([0326d33](https://github.com/communitiesuk/hfu-share-webapp/commit/0326d33bc96c6337357e92cb4c4dd7d6a4b32116))

## [2.37.0](https://github.com/communitiesuk/hfu-share-webapp/compare/2.36.1...2.37.0) (2026-12-15)


### Features

* HFUDS-206 Add warning log to unrestricted user downloads ([#399](https://github.com/communitiesuk/hfu-share-webapp/issues/399)) ([7b710b5](https://github.com/communitiesuk/hfu-share-webapp/commit/7b710b5cdaa1aae2d770cf0477bb42fb1016b6e3))
* HFUDS-26 email when new admin user created ([#398](https://github.com/communitiesuk/hfu-share-webapp/issues/398)) ([2983593](https://github.com/communitiesuk/hfu-share-webapp/commit/2983593b157f3da3d2d5c7f5880ea19d82fd2f5c))
* HFURB-4425 add logging of the request time metrics to sentry ([#397](https://github.com/communitiesuk/hfu-share-webapp/issues/397)) ([7098f16](https://github.com/communitiesuk/hfu-share-webapp/commit/7098f1601e8fd2bcc69938b96d505e952fcea40f))


### Bug Fixes

* HFURB-4414 make sure the middleware timing actually runs ([#394](https://github.com/communitiesuk/hfu-share-webapp/issues/394)) ([f25940e](https://github.com/communitiesuk/hfu-share-webapp/commit/f25940e7092f32af6188297eb5c4058ca8d39394))

## [2.36.1](https://github.com/communitiesuk/hfu-share-webapp/compare/2.36.0...2.36.1) (2026-12-07)


### Bug Fixes

* Upgrade Django to 5.2.20 ([#392](https://github.com/communitiesuk/hfu-share-webapp/issues/392)) ([79c907e](https://github.com/communitiesuk/hfu-share-webapp/commit/79c907ef491431118b127e7ab352e5e7570c1ce6))

## [2.36.0](https://github.com/communitiesuk/hfu-share-webapp/compare/2.35.0...2.36.0) (2026-12-03)


### Features

* HFURB-3184 add fix guests on closed ars script [migration] ([#383](https://github.com/communitiesuk/hfu-share-webapp/issues/383)) ([0ae8b11](https://github.com/communitiesuk/hfu-share-webapp/commit/0ae8b11651f9fcfed2a67ecd9e97e3c5714b36d8))


### Bug Fixes

* HFURB-4039 redirect to the select page if no data on confirm details page ([#387](https://github.com/communitiesuk/hfu-share-webapp/issues/387)) ([7575198](https://github.com/communitiesuk/hfu-share-webapp/commit/75751984a7a33acb582920e44df16c2c00858eb7))
* HFURB-4404 prevent errors on age checks when age is none ([#384](https://github.com/communitiesuk/hfu-share-webapp/issues/384)) ([c3b78dd](https://github.com/communitiesuk/hfu-share-webapp/commit/c3b78dd540affcaca0aadde3786165b4526d26bd))

## [2.35.0](https://github.com/communitiesuk/hfu-share-webapp/compare/2.34.0...2.35.0) (2026-12-01)


### Features

* upgrade MOJ Frontend to v12.0.1 ([#373](https://github.com/communitiesuk/hfu-share-webapp/issues/373)) ([3a3441f](https://github.com/communitiesuk/hfu-share-webapp/commit/3a3441f024bb4ca6dcfdfa41512e7354e6b0ad93))


### Bug Fixes

* address regression where we had multiple places to write gov and moj frontend version by using import maps ([#372](https://github.com/communitiesuk/hfu-share-webapp/issues/372)) ([4c72c96](https://github.com/communitiesuk/hfu-share-webapp/commit/4c72c96fd6888e947072154057a4a281a4f7ebd0))
* don't show "None" for empty interaction notes ([#381](https://github.com/communitiesuk/hfu-share-webapp/issues/381)) ([5199f64](https://github.com/communitiesuk/hfu-share-webapp/commit/5199f644744752c0971742a76876757401e8d264))
* set more location fields on accommodation assign ([#370](https://github.com/communitiesuk/hfu-share-webapp/issues/370)) ([b8d59aa](https://github.com/communitiesuk/hfu-share-webapp/commit/b8d59aa27c30c0f9998c880a023d68919fbfb646))

## [2.34.0](https://github.com/communitiesuk/hfu-share-webapp/compare/2.33.0...2.34.0) (2026-11-26)


### Features

* HFURB-4365 store labels as plain strings ([#365](https://github.com/communitiesuk/hfu-share-webapp/issues/365)) ([7b97a6b](https://github.com/communitiesuk/hfu-share-webapp/commit/7b97a6b35f77066226a7736a432480c32f1c3ac5))
* HFURB-4365 update VIR statuses to match those of UAMs ([#361](https://github.com/communitiesuk/hfu-share-webapp/issues/361)) ([b599c0d](https://github.com/communitiesuk/hfu-share-webapp/commit/b599c0d2b348bbbadf42a5d1e572682b449ed2be))


### Bug Fixes

* add script to update local authorities from a file ([#369](https://github.com/communitiesuk/hfu-share-webapp/issues/369)) ([b0dae10](https://github.com/communitiesuk/hfu-share-webapp/commit/b0dae106f75843dd967e7cb2f2d0c12743ec5fb3))
* browser test seeder prefixed ids (improvements) ([#185](https://github.com/communitiesuk/hfu-share-webapp/issues/185)) ([cb027d8](https://github.com/communitiesuk/hfu-share-webapp/commit/cb027d843277041e97524b39cddc10e3b1e420ac))
* HFURB 4401 guest edit missing group link ([#364](https://github.com/communitiesuk/hfu-share-webapp/issues/364)) ([517c7d2](https://github.com/communitiesuk/hfu-share-webapp/commit/517c7d2841d01b36d4900bdedc0bcdf71d78170b))
* replace turquoise with teal as turquoise is deprecated ([#362](https://github.com/communitiesuk/hfu-share-webapp/issues/362)) ([7accc00](https://github.com/communitiesuk/hfu-share-webapp/commit/7accc004f176e579de67580ada696e962811bc59))
* use the right role for seeding the browser test data ([#367](https://github.com/communitiesuk/hfu-share-webapp/issues/367)) ([780fa64](https://github.com/communitiesuk/hfu-share-webapp/commit/780fa6469cae47855f3b0d773b74b7877c09059e))


### Performance Improvements

* create SQL querys to help with filtering, sorting and counting through the DB rather than with python ([#337](https://github.com/communitiesuk/hfu-share-webapp/issues/337)) ([2f9418a](https://github.com/communitiesuk/hfu-share-webapp/commit/2f9418a2bb708debb71229cb18d351498ead61a1))

## [2.33.0](https://github.com/communitiesuk/hfu-share-webapp/compare/2.32.0...2.33.0) (2026-11-24)


### Features

* [migration] add eligible child edit flag option to guests edit form for ops users (HFURB-4277) ([#349](https://github.com/communitiesuk/hfu-share-webapp/issues/349)) ([b93391f](https://github.com/communitiesuk/hfu-share-webapp/commit/b93391feb1ba31ba29ac0265e265d869240061f9))
* add history view for ATSAC (HFURB-4275) ([#355](https://github.com/communitiesuk/hfu-share-webapp/issues/355)) ([f3a4dff](https://github.com/communitiesuk/hfu-share-webapp/commit/f3a4dff4946ec71fc496705c482a1a74b143035f))
* ARs created from a partial split gain new created_at and created_by values (HFURB-4397) ([#358](https://github.com/communitiesuk/hfu-share-webapp/issues/358)) ([bfd78b3](https://github.com/communitiesuk/hfu-share-webapp/commit/bfd78b3ffdd362db5d90de92099a6aaa00075e4a))
* HFURB-4275 add the forms for the status checks ([#353](https://github.com/communitiesuk/hfu-share-webapp/issues/353)) ([ba24bf7](https://github.com/communitiesuk/hfu-share-webapp/commit/ba24bf7a61fc51e0687500433f7a50b543500eec))
* HFURB-4330 remove old properties and add Eligible child name to the list view and the overview ([#359](https://github.com/communitiesuk/hfu-share-webapp/issues/359)) ([10c7946](https://github.com/communitiesuk/hfu-share-webapp/commit/10c79462660325b6fe917666cd04af67a3c7b119))


### Bug Fixes

* stop assigning an LA from moving records already in another LA ([#352](https://github.com/communitiesuk/hfu-share-webapp/issues/352)) ([42bbebd](https://github.com/communitiesuk/hfu-share-webapp/commit/42bbebd02dc5b6282c69fa064f62ac2026227c29))

## [2.32.0](https://github.com/communitiesuk/hfu-share-webapp/compare/2.31.0...2.32.0) (2026-11-19)


### Features

* AR uam status is recalculated during rematch and reassign if new AR was created ([#350](https://github.com/communitiesuk/hfu-share-webapp/issues/350)) ([6c04d35](https://github.com/communitiesuk/hfu-share-webapp/commit/6c04d359f0cb8ea812286fd413cea538fd299ee0))
* HFURB-4275 add method and interaction for updating the uam ([#345](https://github.com/communitiesuk/hfu-share-webapp/issues/345)) ([9ff52f0](https://github.com/communitiesuk/hfu-share-webapp/commit/9ff52f0eb203ff818c0ec8d1534ab15754bfec05))
* HFURB-4275 add the summary page for the UAM checks ([#341](https://github.com/communitiesuk/hfu-share-webapp/issues/341)) ([4dfde7f](https://github.com/communitiesuk/hfu-share-webapp/commit/4dfde7faae1fc618d200eaaea0e15469e68dff45))
* HFURB-4381 add feature flag for the UAMs checks work ([#343](https://github.com/communitiesuk/hfu-share-webapp/issues/343)) ([a337596](https://github.com/communitiesuk/hfu-share-webapp/commit/a337596c844bd6b404b9bf35ca811b21242cee50))

## [2.31.0](https://github.com/communitiesuk/hfu-share-webapp/compare/2.30.0...2.31.0) (2026-11-17)


### Features

* [migration] add new checks fields to sponshorship cert form (HFURB-4271) ([#324](https://github.com/communitiesuk/hfu-share-webapp/issues/324)) ([3c4ea33](https://github.com/communitiesuk/hfu-share-webapp/commit/3c4ea33ab06394d88be83fdd9fe15800d46e6ee8))
* add application status tag to overview (HFURB-4273) ([#328](https://github.com/communitiesuk/hfu-share-webapp/issues/328)) ([b0d9be5](https://github.com/communitiesuk/hfu-share-webapp/commit/b0d9be59086becd9f3ead0a63fb6e9b5f6979b48))
* add application status to ATSAC list view and filters (HFURB-4274) ([#329](https://github.com/communitiesuk/hfu-share-webapp/issues/329)) ([ec337a1](https://github.com/communitiesuk/hfu-share-webapp/commit/ec337a14c8ebae07549b0b4e3dc333b10b9d6e67))
* add counter to ATSAC tile (HFURB-4272) ([#331](https://github.com/communitiesuk/hfu-share-webapp/issues/331)) ([53efa9c](https://github.com/communitiesuk/hfu-share-webapp/commit/53efa9c22aaf551e31005bc2b63cc1f1f0d67366))
* add EOI explainer and add EOI host to sponsor properties tab (HFURB-3996) ([#339](https://github.com/communitiesuk/hfu-share-webapp/issues/339)) ([41cf328](https://github.com/communitiesuk/hfu-share-webapp/commit/41cf328237985c3f03c14ffe0037d82ccd83c17e))
* remove extra button under side nav on record overviews ([#336](https://github.com/communitiesuk/hfu-share-webapp/issues/336)) ([f62318e](https://github.com/communitiesuk/hfu-share-webapp/commit/f62318ea3ce161f0d06cbf9fcef8110126c46d19))


### Bug Fixes

* filter duplicate accommodations from primary sponsor options ([#342](https://github.com/communitiesuk/hfu-share-webapp/issues/342)) ([de4ceb1](https://github.com/communitiesuk/hfu-share-webapp/commit/de4ceb1aff8ee904fad4ce78e85051c0cfb00711))
* filter duplicate accommodations from rematch options ([#340](https://github.com/communitiesuk/hfu-share-webapp/issues/340)) ([c248e00](https://github.com/communitiesuk/hfu-share-webapp/commit/c248e00e21ac9420a3b1544768a49db322a0d2d6))

## [2.30.0](https://github.com/communitiesuk/hfu-share-webapp/compare/2.29.0...2.30.0) (2026-11-11)


### Features

* HFURB-2853 switch record pages to side navigation ([#276](https://github.com/communitiesuk/hfu-share-webapp/issues/276)) ([28b5ad7](https://github.com/communitiesuk/hfu-share-webapp/commit/28b5ad7c23a7e2eee9097c8c6025e1cfe1fe626d))
* HFURB-4267 add some text related to DBS checks to explain them a bit more ([#321](https://github.com/communitiesuk/hfu-share-webapp/issues/321)) ([5a15146](https://github.com/communitiesuk/hfu-share-webapp/commit/5a15146617bbed8e9eee909c8736e812515581d5))
* HFURB-4309 update the layout of filters to match MOJ Frontend recommendations ([#280](https://github.com/communitiesuk/hfu-share-webapp/issues/280)) ([cae9f2c](https://github.com/communitiesuk/hfu-share-webapp/commit/cae9f2cedaf7701f5e5de1a6925cf1e15bab89ba))


### Bug Fixes

* HFURB-2853 use fetch to reload the content of the page and maintain the location ([#291](https://github.com/communitiesuk/hfu-share-webapp/issues/291)) ([29707c5](https://github.com/communitiesuk/hfu-share-webapp/commit/29707c5a3205c8fc3472eebb4b9baf77dc817862))

## [2.29.0](https://github.com/communitiesuk/hfu-share-webapp/compare/2.28.0...2.29.0) (2026-11-10)


### Features

* HFURB-4265 update the VIR acronym to mainly say visa information requests ([#320](https://github.com/communitiesuk/hfu-share-webapp/issues/320)) ([cab8ffb](https://github.com/communitiesuk/hfu-share-webapp/commit/cab8ffb8bb83016811a3821a08ed8bc1faad2ac1))
* update guidance on local authority selection screen when requesting access (HFURB-1006) ([#314](https://github.com/communitiesuk/hfu-share-webapp/issues/314)) ([648dad9](https://github.com/communitiesuk/hfu-share-webapp/commit/648dad99f155109fcae31d2846cf7218249a685b))

## [2.28.0](https://github.com/communitiesuk/hfu-share-webapp/compare/2.27.0...2.28.0) (2026-11-02)


### Features

* HFURB-4314 move pages onto shared page base ([#288](https://github.com/communitiesuk/hfu-share-webapp/issues/288)) ([63565cb](https://github.com/communitiesuk/hfu-share-webapp/commit/63565cb6b60f73580e11421bc8b3b4025d99fb73))
* HFURB-4314++ notification banner content width ([#289](https://github.com/communitiesuk/hfu-share-webapp/issues/289)) ([c3bbc95](https://github.com/communitiesuk/hfu-share-webapp/commit/c3bbc952d75f67315cc907566300c20c41309b83))

## [2.27.0](https://github.com/communitiesuk/hfu-share-webapp/compare/2.26.1...2.27.0) (2026-10-28)


### Features

* HFURB-4185 update the colours from light blue to light grey on some backgrounds ([#300](https://github.com/communitiesuk/hfu-share-webapp/issues/300)) ([6b6e773](https://github.com/communitiesuk/hfu-share-webapp/commit/6b6e7735d654099cafc98d54f907852bbffc0ed5))


### Bug Fixes

* Fix uv lock to keep it in sync ([#301](https://github.com/communitiesuk/hfu-share-webapp/issues/301)) ([02b9e4f](https://github.com/communitiesuk/hfu-share-webapp/commit/02b9e4f1f1c8072398fe8ee38e34e75f850f2d0b))

## [2.26.1](https://github.com/communitiesuk/hfu-share-webapp/compare/2.26.0...2.26.1) (2026-10-23)


### Bug Fixes

* typo in seeder ([#295](https://github.com/communitiesuk/hfu-share-webapp/issues/295)) ([2ab6694](https://github.com/communitiesuk/hfu-share-webapp/commit/2ab6694017a59dcd79aaa5542db5f55e9d482ac5))

## [2.26.0](https://github.com/communitiesuk/hfu-share-webapp/compare/2.25.0...2.26.0) (2026-10-20)


### Features

* HFURB-4278 update MOJ Frontend to v11.1.0 ([#279](https://github.com/communitiesuk/hfu-share-webapp/issues/279)) ([b4767a6](https://github.com/communitiesuk/hfu-share-webapp/commit/b4767a61ef59abe44da0d4959d9522ca6ff7dad1))


### Bug Fixes

* HFURB-3844 allow two accommodations without postcodes to be selected for deduplication ([#285](https://github.com/communitiesuk/hfu-share-webapp/issues/285)) ([8744daa](https://github.com/communitiesuk/hfu-share-webapp/commit/8744daacaad6a7a4d269fab39555c8be21c83c91))

## [2.25.0](https://github.com/communitiesuk/hfu-share-webapp/compare/2.24.0...2.25.0) (2026-10-16)


### Features

* create process duplicate accommodations script ([#272](https://github.com/communitiesuk/hfu-share-webapp/issues/272)) ([a5b1651](https://github.com/communitiesuk/hfu-share-webapp/commit/a5b16514285fa005c819089aaf32ef93f5c7542d))

## [2.24.0](https://github.com/communitiesuk/hfu-share-webapp/compare/2.23.1...2.24.0) (2026-10-15)


### Features

* HFURB-4167 move the scripts into a command class to be run with python manage ([#268](https://github.com/communitiesuk/hfu-share-webapp/issues/268)) ([d658f93](https://github.com/communitiesuk/hfu-share-webapp/commit/d658f93aabab17a35271a8f7a5b85059cd44d6cb))


### Bug Fixes

* HFURB-4226 expand ukvi acronym ([#252](https://github.com/communitiesuk/hfu-share-webapp/issues/252)) ([129ba27](https://github.com/communitiesuk/hfu-share-webapp/commit/129ba27dd0293a8891c3e7af24e4900394ab312d))
* make some simple copy fixes as per the design ([#273](https://github.com/communitiesuk/hfu-share-webapp/issues/273)) ([aa16481](https://github.com/communitiesuk/hfu-share-webapp/commit/aa1648184c2375d78e6a76040730d3a6b12af43b))
* use support_js_module_import_aggregation to enable fingerprinting of asset files imported in the JS ([#275](https://github.com/communitiesuk/hfu-share-webapp/issues/275)) ([4123ca6](https://github.com/communitiesuk/hfu-share-webapp/commit/4123ca68d67a3c91741d4b74a665d928c60a8c41))

## [2.23.1](https://github.com/communitiesuk/hfu-share-webapp/compare/2.23.0...2.23.1) (2026-10-13)


### Bug Fixes

* fix incorrect exclude value in pre commit hook ([#269](https://github.com/communitiesuk/hfu-share-webapp/issues/269)) ([44f7e66](https://github.com/communitiesuk/hfu-share-webapp/commit/44f7e66d2cbb865a18dca361d3d602c8031d8fa1))
* HFURB-4168 - replace links with buttons and use shared template for add another item ([#257](https://github.com/communitiesuk/hfu-share-webapp/issues/257)) ([d630557](https://github.com/communitiesuk/hfu-share-webapp/commit/d630557340444387d14972b22ddc3cb1c1aa354c))
* silence the msal form_post warning in test output (HFURB-3919) ([#271](https://github.com/communitiesuk/hfu-share-webapp/issues/271)) ([8ae108a](https://github.com/communitiesuk/hfu-share-webapp/commit/8ae108a4536712f37716483e0fa2bd09e5adc1f4))
* update method for entering text into searchable select in reassignment request tests ([#263](https://github.com/communitiesuk/hfu-share-webapp/issues/263)) ([a437b35](https://github.com/communitiesuk/hfu-share-webapp/commit/a437b35791ceedb7044a79f7f114db728cd71e0d))
* update UPE acronym to be full on first instance (HFURB-4227) ([#261](https://github.com/communitiesuk/hfu-share-webapp/issues/261)) ([d4aed85](https://github.com/communitiesuk/hfu-share-webapp/commit/d4aed8514e83f1c04c248839c75920a4307115b0))

## [2.23.0](https://github.com/communitiesuk/hfu-share-webapp/compare/2.22.0...2.23.0) (2026-10-06)


### Features

* HFURB-3373 create script to fix ARs where the LA name is [Null] ([#260](https://github.com/communitiesuk/hfu-share-webapp/issues/260)) ([395a15f](https://github.com/communitiesuk/hfu-share-webapp/commit/395a15f08de20dbba65023b051fc2b1f746a11dc))


### Bug Fixes

* HFURB-3373 add admin filters and actions to fix [Null] ltla or utla names ([#262](https://github.com/communitiesuk/hfu-share-webapp/issues/262)) ([7d4dc98](https://github.com/communitiesuk/hfu-share-webapp/commit/7d4dc9832dbb199d9f4d884b30b06f623c72488e))
* load all custom JS from a single file and remove unused JS ([#256](https://github.com/communitiesuk/hfu-share-webapp/issues/256)) ([2a3e08a](https://github.com/communitiesuk/hfu-share-webapp/commit/2a3e08a122b8c625131e6f4f24c074babc2e145e))

## [2.22.0](https://github.com/communitiesuk/hfu-share-webapp/compare/2.21.0...2.22.0) (2026-10-01)


### Features

* add new unitary authorities ([#239](https://github.com/communitiesuk/hfu-share-webapp/issues/239)) ([e1f86bc](https://github.com/communitiesuk/hfu-share-webapp/commit/e1f86bce1888bed86cdb6ddc49c9781ca62a490a))
* HFURB-4055 block inline styles using the content security policy ([#249](https://github.com/communitiesuk/hfu-share-webapp/issues/249)) ([0fe1722](https://github.com/communitiesuk/hfu-share-webapp/commit/0fe1722f0153d9c6d051563833f70a1cb4f3e31c))
* HFURB-4056 add linter to check for HTML in python code ([#248](https://github.com/communitiesuk/hfu-share-webapp/issues/248)) ([f5d310f](https://github.com/communitiesuk/hfu-share-webapp/commit/f5d310f1d150c3ef0ed61e3a35ed6c07b6bb0bc0))
* update GOV.UK Frontend to v6.5.1 ([#242](https://github.com/communitiesuk/hfu-share-webapp/issues/242)) ([eb30e2c](https://github.com/communitiesuk/hfu-share-webapp/commit/eb30e2c798e936d8ff2b2f53ec4990f6d9031bf0))


### Bug Fixes

* create a mixin to share test utils code ([#254](https://github.com/communitiesuk/hfu-share-webapp/issues/254)) ([456e11d](https://github.com/communitiesuk/hfu-share-webapp/commit/456e11d8e28b7cde0b94a62c1ea58101253a10eb))

## [2.21.0](https://github.com/communitiesuk/hfu-share-webapp/compare/2.20.0...2.21.0) (2026-09-29)


### Features

* Add admin action to redact volunteer PII ([#213](https://github.com/communitiesuk/hfu-share-webapp/issues/213)) ([84e64ea](https://github.com/communitiesuk/hfu-share-webapp/commit/84e64eafdafd4e8a2da384d356b7939b7e0100fe))
* add browser test as part of the pipeline ([#225](https://github.com/communitiesuk/hfu-share-webapp/issues/225)) ([711f999](https://github.com/communitiesuk/hfu-share-webapp/commit/711f999391d48205e63ed8d7e8a0ad9dcdaaa61c))


### Bug Fixes

* HFURB-4056 create link helper to replace HTML links in python focusing on the cancel link ([#236](https://github.com/communitiesuk/hfu-share-webapp/issues/236)) ([d3161d9](https://github.com/communitiesuk/hfu-share-webapp/commit/d3161d943244b4aad1ebcd3d857abacdb5f6057b))
* HFURB-4056 make link helper to replace HTML in python files ([#245](https://github.com/communitiesuk/hfu-share-webapp/issues/245)) ([a075a8d](https://github.com/communitiesuk/hfu-share-webapp/commit/a075a8d35157bbb693f3e72f42e7e3c5441f10e5))
* HFURB-4056 make the app use a single tag helper ([#243](https://github.com/communitiesuk/hfu-share-webapp/issues/243)) ([9f880c8](https://github.com/communitiesuk/hfu-share-webapp/commit/9f880c8c198c20a3e9e0cd8dbd016d33d6968386))
* HFURB-4056 replace inline HTML in the uses of the HTML class ([#237](https://github.com/communitiesuk/hfu-share-webapp/issues/237)) ([78de8ce](https://github.com/communitiesuk/hfu-share-webapp/commit/78de8ce602b1822cd06c7e57e028f427697c5e0e))
* HFURB-4056 replace usage of format_html ([#246](https://github.com/communitiesuk/hfu-share-webapp/issues/246)) ([577dc23](https://github.com/communitiesuk/hfu-share-webapp/commit/577dc231c32043e7ad1ef1468d245222b776aa13))
* move the building of the test users out of the browser tests so they can be shared in app code and browser code ([#241](https://github.com/communitiesuk/hfu-share-webapp/issues/241)) ([e8a1208](https://github.com/communitiesuk/hfu-share-webapp/commit/e8a1208810d067305e3282eccf0546910a60a183))
* use the correct relationship to fetch checks from DB to show on records ([#250](https://github.com/communitiesuk/hfu-share-webapp/issues/250)) ([98cb4d5](https://github.com/communitiesuk/hfu-share-webapp/commit/98cb4d586b10670a8080b075ee86809e05339d9e))

## [2.20.0](https://github.com/communitiesuk/hfu-share-webapp/compare/2.19.0...2.20.0) (2026-09-21)


### Features

* add logging to update_guest_titles_action ([#230](https://github.com/communitiesuk/hfu-share-webapp/issues/230)) ([fbf348d](https://github.com/communitiesuk/hfu-share-webapp/commit/fbf348d06b2e1821efc1c5d3a8b2a7bd2931634c))
* HFURB-4055 move inline styles out and using classes ([#226](https://github.com/communitiesuk/hfu-share-webapp/issues/226)) ([0c8f630](https://github.com/communitiesuk/hfu-share-webapp/commit/0c8f63074c2bf9de9772c3ba5997a8db3fe7eabb))
* HFURB-4055 remove inline styles from the cookie JS and add browser tests ([#227](https://github.com/communitiesuk/hfu-share-webapp/issues/227)) ([b0e089d](https://github.com/communitiesuk/hfu-share-webapp/commit/b0e089d3493cf140b927e0d9b177cce6144c1e90))


### Bug Fixes

* HFURB-2380 - update pagination to match the GDS design and recommendations ([#220](https://github.com/communitiesuk/hfu-share-webapp/issues/220)) ([b530524](https://github.com/communitiesuk/hfu-share-webapp/commit/b5305243c4e2575e94c2cb24af1a7a234a604f83))
* HFURB-4055 move inline admin scripts into style sheets ([#232](https://github.com/communitiesuk/hfu-share-webapp/issues/232)) ([c7909cc](https://github.com/communitiesuk/hfu-share-webapp/commit/c7909cc287b1411df1ffeef7b8581bf751c1ed5d))
* make sure to set cookies with the correct domain when in dev ([#233](https://github.com/communitiesuk/hfu-share-webapp/issues/233)) ([7e28c86](https://github.com/communitiesuk/hfu-share-webapp/commit/7e28c8640445ae4cfec5481cb541fcf73b43dbbc))

## [2.19.0](https://github.com/communitiesuk/hfu-share-webapp/compare/2.18.0...2.19.0) (2026-09-17)


### Features

* HFURB-4171 update the webapp to use GOV.UK Frontend v6.5.0 ([#215](https://github.com/communitiesuk/hfu-share-webapp/issues/215)) ([cef1b0f](https://github.com/communitiesuk/hfu-share-webapp/commit/cef1b0fc10a766ff5da4824c42869f2b5e347273))


### Bug Fixes

* correctly calculates a partial split during rematch/reassign and sets edited_in_app to True for split guests (HFURB-4190) ([#223](https://github.com/communitiesuk/hfu-share-webapp/issues/223)) ([57c3d67](https://github.com/communitiesuk/hfu-share-webapp/commit/57c3d676299066b42026f70654a2affd010d46a0))
* generate title on principal record after guest dedupe ([#221](https://github.com/communitiesuk/hfu-share-webapp/issues/221)) ([d921d10](https://github.com/communitiesuk/hfu-share-webapp/commit/d921d109806b27b1ea71160a9edd9fb25b48454a))
* HFURB-4108 update error messages for date fields ([#214](https://github.com/communitiesuk/hfu-share-webapp/issues/214)) ([6a3249d](https://github.com/communitiesuk/hfu-share-webapp/commit/6a3249d583405c9431ef2335611143c9cb3e17de))
* HFURB-4154 add legends for radio questions that did not have any ([#218](https://github.com/communitiesuk/hfu-share-webapp/issues/218)) ([0fd2933](https://github.com/communitiesuk/hfu-share-webapp/commit/0fd293317a55130082715d8d7c4f4d25490afacc))
* update the download data browser tests ([#224](https://github.com/communitiesuk/hfu-share-webapp/issues/224)) ([ea02795](https://github.com/communitiesuk/hfu-share-webapp/commit/ea02795de0c7ee7050282ab69d760b3445d887b3))

## [2.18.0](https://github.com/communitiesuk/hfu-share-webapp/compare/2.17.0...2.18.0) (2026-09-15)


### Features

* add new browser test ltla ([#192](https://github.com/communitiesuk/hfu-share-webapp/issues/192)) ([9e3d71b](https://github.com/communitiesuk/hfu-share-webapp/commit/9e3d71b87e09769f2feba397b1d78cd2ab3aecf2))
* change auth flow to handle Value Error: state mismatch auth errors better (HFURB-4172) ([#217](https://github.com/communitiesuk/hfu-share-webapp/issues/217)) ([a8a00a8](https://github.com/communitiesuk/hfu-share-webapp/commit/a8a00a89d36add140860b2e83f9938c1022ccb34))


### Bug Fixes

* HFURB-4081 - update alt text for MHCLG logo ([#208](https://github.com/communitiesuk/hfu-share-webapp/issues/208)) ([c41d397](https://github.com/communitiesuk/hfu-share-webapp/commit/c41d397e4103b7a8f301417c4e034870f7ef2901))
* HFURB-4089 replace gds templates to exclude the number prefix for the first item in radio and checkbox questions ([#200](https://github.com/communitiesuk/hfu-share-webapp/issues/200)) ([7e06b7f](https://github.com/communitiesuk/hfu-share-webapp/commit/7e06b7fba12c98d663c3ff3853937b342366b07a))
* HFURB-4095 add label to multi inputs and add back missing hints ([#211](https://github.com/communitiesuk/hfu-share-webapp/issues/211)) ([6a6ca50](https://github.com/communitiesuk/hfu-share-webapp/commit/6a6ca508abe6d5d2f9e90e8018d12485c383b4bc))
* HFURB-4110 add error summary to pages where it was missing and novalidate to forms to disable browser validation ([#206](https://github.com/communitiesuk/hfu-share-webapp/issues/206)) ([6f26ca5](https://github.com/communitiesuk/hfu-share-webapp/commit/6f26ca5e37d412b1bf8831346d94cb09f5034f38))
* HFURB-4154 make sure boolean fields use fieldset and legend ([#212](https://github.com/communitiesuk/hfu-share-webapp/issues/212)) ([537f21d](https://github.com/communitiesuk/hfu-share-webapp/commit/537f21db7c87aeac31ed428e7a3ac1248cce724d))
* HFURB-4155 add aria-label to the pagination numbers ([#209](https://github.com/communitiesuk/hfu-share-webapp/issues/209)) ([fda5ae1](https://github.com/communitiesuk/hfu-share-webapp/commit/fda5ae190d1b5ad5aed30ccfd48bc01b6e5e1550))
* replace text areas that were one line line with a normal text field ([#207](https://github.com/communitiesuk/hfu-share-webapp/issues/207)) ([33b4537](https://github.com/communitiesuk/hfu-share-webapp/commit/33b45377191a1709cb5f0c14981aaca2ee462181))

## [2.17.0](https://github.com/communitiesuk/hfu-share-webapp/compare/2.16.0...2.17.0) (2026-09-10)


### Features

* HFURB-4010 derive deduplication step headings and titles from the views ([#202](https://github.com/communitiesuk/hfu-share-webapp/issues/202)) ([10a1e72](https://github.com/communitiesuk/hfu-share-webapp/commit/10a1e72c309ba918a3ca8891f7e8e093f4013726))
* HFURB-4010 make page titles unique per step with GOV.UK suffix ([#201](https://github.com/communitiesuk/hfu-share-webapp/issues/201)) ([ab8ffbd](https://github.com/communitiesuk/hfu-share-webapp/commit/ab8ffbd54e0404fb51ed18a166d1c415cf7c645c))
* HFURB-4010 migrate all hardcoded page headings to view-declared identities ([#205](https://github.com/communitiesuk/hfu-share-webapp/issues/205)) ([630b6d3](https://github.com/communitiesuk/hfu-share-webapp/commit/630b6d3844b219afd0bc44d0f33b28c749961d23))
* HFURB-4076 - enable primary sponsor and accommodation for users ([#173](https://github.com/communitiesuk/hfu-share-webapp/issues/173)) ([4929024](https://github.com/communitiesuk/hfu-share-webapp/commit/49290244671fc8aea97069608514afadadb914eb))


### Bug Fixes

* address some issues with the accessibility tests ([#171](https://github.com/communitiesuk/hfu-share-webapp/issues/171)) ([8d63573](https://github.com/communitiesuk/hfu-share-webapp/commit/8d63573453bd25832df1d7f44daaec0928a6391a))
* browser test seeder private random number generator ([#175](https://github.com/communitiesuk/hfu-share-webapp/issues/175)) ([5d68c0d](https://github.com/communitiesuk/hfu-share-webapp/commit/5d68c0db612b4409e7a0d0c60b3fe6c61f8017be))
* HFURB-4013 - make sure checkboxes in the filters use a fieldset with a legend rather than a label ([#189](https://github.com/communitiesuk/hfu-share-webapp/issues/189)) ([5adc633](https://github.com/communitiesuk/hfu-share-webapp/commit/5adc633fdf98332bc565ca15a0c63c9f5490aaab))
* HFURB-4018 table sorting has correct styles and has aria attributes added ([#184](https://github.com/communitiesuk/hfu-share-webapp/issues/184)) ([ecab087](https://github.com/communitiesuk/hfu-share-webapp/commit/ecab0871fb08ea91602e3fc4939a07c75e2fadb2))
* HFURB-4022 remove aria-label as it was confusing screen reader ([#188](https://github.com/communitiesuk/hfu-share-webapp/issues/188)) ([fba6faa](https://github.com/communitiesuk/hfu-share-webapp/commit/fba6faaefae3818aacfe0a45a4757e222ae18407))
* HFURB-4098 remove intractability of submit button ([#181](https://github.com/communitiesuk/hfu-share-webapp/issues/181)) ([9cc33c4](https://github.com/communitiesuk/hfu-share-webapp/commit/9cc33c461635df54bc1a71d50e4ea5f5b5327182))
* HFURB-4100 add aria-expanded tag to the filter table ([#182](https://github.com/communitiesuk/hfu-share-webapp/issues/182)) ([afd42e1](https://github.com/communitiesuk/hfu-share-webapp/commit/afd42e1eb5c97ad4373eb87113409fd90b5ad339))
* HFURB-4127 update request access to use a secondary heading ([#191](https://github.com/communitiesuk/hfu-share-webapp/issues/191)) ([6bbdc6b](https://github.com/communitiesuk/hfu-share-webapp/commit/6bbdc6b8314c52320b3f5c2f95d442150919ff97))
* HFURB-4128 make sure we use headings and labels in the request access form ([#194](https://github.com/communitiesuk/hfu-share-webapp/issues/194)) ([4497eed](https://github.com/communitiesuk/hfu-share-webapp/commit/4497eede6409b0673b845da8875b6e39147cef62))
* HFURB-4129 update the filter heading to use h2 ([#195](https://github.com/communitiesuk/hfu-share-webapp/issues/195)) ([7d83899](https://github.com/communitiesuk/hfu-share-webapp/commit/7d838997ae03e3708ea19185dc275ca4b34b3a88))
* HFURB-4131 replace layout table with summary list ([#197](https://github.com/communitiesuk/hfu-share-webapp/issues/197)) ([d7c97c4](https://github.com/communitiesuk/hfu-share-webapp/commit/d7c97c4523c94d40f30aafebc2a046082dcad34d))
* HFURB-4132/4133 use summary list for read only fields ([#198](https://github.com/communitiesuk/hfu-share-webapp/issues/198)) ([5feda06](https://github.com/communitiesuk/hfu-share-webapp/commit/5feda06acac96928282a9542e1aef8a23dc74e13))
* HFURB-4134 update title like text in dedupe flow to use h2 ([#199](https://github.com/communitiesuk/hfu-share-webapp/issues/199)) ([e2e821d](https://github.com/communitiesuk/hfu-share-webapp/commit/e2e821dfac23a8e0b17a9dd01e812357774300ea))
* stop the browser test seeder importing test_utils, which is not in the image ([#177](https://github.com/communitiesuk/hfu-share-webapp/issues/177)) ([a7da1aa](https://github.com/communitiesuk/hfu-share-webapp/commit/a7da1aa30b306c527fed00b1413432b0584fca9b))

## [2.16.0](https://github.com/communitiesuk/hfu-share-webapp/compare/2.15.0...2.16.0) (2026-09-07)


### Features

* HFURB-4046 add the safeguarding journey browser tests ([#160](https://github.com/communitiesuk/hfu-share-webapp/issues/160)) ([aa6f936](https://github.com/communitiesuk/hfu-share-webapp/commit/aa6f936310f1459bf16131650a64e8d5d2cfd836))
* release guest dedupe (HFURB-4107) ([#155](https://github.com/communitiesuk/hfu-share-webapp/issues/155)) ([99a7e70](https://github.com/communitiesuk/hfu-share-webapp/commit/99a7e70db91f3ad2533317b2c3ee1bff65d58add))


### Bug Fixes

* add workflow to allow user triggered seeding and wiping of browser test data ([#165](https://github.com/communitiesuk/hfu-share-webapp/issues/165)) ([b42905e](https://github.com/communitiesuk/hfu-share-webapp/commit/b42905ea2e5bb9617c980de3799a3b73617d4a78))
* ensure that faker generates unqiue data ([#151](https://github.com/communitiesuk/hfu-share-webapp/issues/151)) ([f7aa6b8](https://github.com/communitiesuk/hfu-share-webapp/commit/f7aa6b89f7a62689f102ac861714c1669e7a5b4c))
* fix issue with seed script which gave unneeded fail reasons to checks which caused validation to fail ([#169](https://github.com/communitiesuk/hfu-share-webapp/issues/169)) ([0d9ae93](https://github.com/communitiesuk/hfu-share-webapp/commit/0d9ae93b02427ee556698afaf7d8acc39afd0e93))
* HFURB-3997 fall back to Unknown for record names and link titles with no data ([#148](https://github.com/communitiesuk/hfu-share-webapp/issues/148)) ([d3d459e](https://github.com/communitiesuk/hfu-share-webapp/commit/d3d459e21af69963ec0d2fe8eb067c480af1dfc3))
* HFURB-4006 date picker format hints ([#145](https://github.com/communitiesuk/hfu-share-webapp/issues/145)) ([3ace90e](https://github.com/communitiesuk/hfu-share-webapp/commit/3ace90ec4196964da1cbb65504f81d49742b7b52))
* HFURB-4099 update text for guest visa applications link and page ([#154](https://github.com/communitiesuk/hfu-share-webapp/issues/154)) ([18e76fb](https://github.com/communitiesuk/hfu-share-webapp/commit/18e76fbecf4f9198276f82766c184ca4f956ff2d))
* update aria-controls on conditional question to only be there if the radio has conditional content ([#162](https://github.com/communitiesuk/hfu-share-webapp/issues/162)) ([60c336b](https://github.com/communitiesuk/hfu-share-webapp/commit/60c336b2925729e8b70c7ac6cf4096136f6cbf4d))
* update curl to allow the Dockerfile to build ([#158](https://github.com/communitiesuk/hfu-share-webapp/issues/158)) ([001e205](https://github.com/communitiesuk/hfu-share-webapp/commit/001e20561254b0b4d5497f48c8dd53a898756e43))
* use deterministic dob for browser test seeding ([#167](https://github.com/communitiesuk/hfu-share-webapp/issues/167)) ([56f6c9a](https://github.com/communitiesuk/hfu-share-webapp/commit/56f6c9a915b6495c757e5d34997a51ad612bf36b))

## [2.15.0](https://github.com/communitiesuk/hfu-share-webapp/compare/2.14.0...2.15.0) (2026-09-01)


### Features

* add interaction to confirm accommodation flow (HFURB-3034) ([#147](https://github.com/communitiesuk/hfu-share-webapp/issues/147)) ([6832699](https://github.com/communitiesuk/hfu-share-webapp/commit/6832699a4a5747d3754f637d6483752d979e2c98))
* update content for confirm primary accommodation flow (HFURB-4002) ([#149](https://github.com/communitiesuk/hfu-share-webapp/issues/149)) ([0ff0702](https://github.com/communitiesuk/hfu-share-webapp/commit/0ff0702c9e20db752dbebddbe84c1c63848d952c))


### Bug Fixes

* HFURB-3959 - use the right status attribute to check for closure ([#153](https://github.com/communitiesuk/hfu-share-webapp/issues/153)) ([6b62d24](https://github.com/communitiesuk/hfu-share-webapp/commit/6b62d24e6252ae7db0d4045d7f6d09c072b01104))

## [2.14.0](https://github.com/communitiesuk/hfu-share-webapp/compare/2.13.0...2.14.0) (2026-08-27)


### Features

* HFURB-2600 add the journey for selecting primary accommodation and host ([#136](https://github.com/communitiesuk/hfu-share-webapp/issues/136)) ([0f1c7b4](https://github.com/communitiesuk/hfu-share-webapp/commit/0f1c7b471ea75e8c0b9700610fa3e796b7b77214))
* HFURB-4050 script to fix guest with incorrect ar IDs ([#143](https://github.com/communitiesuk/hfu-share-webapp/issues/143)) ([2d7ea7a](https://github.com/communitiesuk/hfu-share-webapp/commit/2d7ea7a262046c4f394e3105219643e4270ac516))
* update AR factory postcode field creation to empty list ([#146](https://github.com/communitiesuk/hfu-share-webapp/issues/146)) ([b6fef2d](https://github.com/communitiesuk/hfu-share-webapp/commit/b6fef2d98d93dc3650cbda38086d8f25781ca4a1))


### Bug Fixes

* update more UAM references to "Applications to sponsor a child" ([#128](https://github.com/communitiesuk/hfu-share-webapp/issues/128)) ([3cc9cfc](https://github.com/communitiesuk/hfu-share-webapp/commit/3cc9cfc180147abdd345b7b09c8c0a54d83fd626))

## [2.13.0](https://github.com/communitiesuk/hfu-share-webapp/compare/2.12.0...2.13.0) (2026-08-25)


### Features

* add browser test for request access journey (HFURB-3970) ([#126](https://github.com/communitiesuk/hfu-share-webapp/issues/126)) ([893164c](https://github.com/communitiesuk/hfu-share-webapp/commit/893164ce285beed701584821da2991e9c3c64e0c))
* add browser test local authority group type ([#129](https://github.com/communitiesuk/hfu-share-webapp/issues/129)) ([158e3e1](https://github.com/communitiesuk/hfu-share-webapp/commit/158e3e1f326242bfbd2e4c5f4d662eb07ce0fbea))
* add deterministic browser test local authority seeder ([#132](https://github.com/communitiesuk/hfu-share-webapp/issues/132)) ([40049dc](https://github.com/communitiesuk/hfu-share-webapp/commit/40049dca9b820ab5627d332c0ba11bdbfed455ff))
* HFURB-3036 AR overview current host accommodation tags ([#120](https://github.com/communitiesuk/hfu-share-webapp/issues/120)) ([21ffd31](https://github.com/communitiesuk/hfu-share-webapp/commit/21ffd317da737e488b4fd58c2554e218af9557a7))
* HFURB-3941 use ManifestStaticFilesStorage to fingerprint asset files ([#117](https://github.com/communitiesuk/hfu-share-webapp/issues/117)) ([3eff882](https://github.com/communitiesuk/hfu-share-webapp/commit/3eff8823b7bebb8b962e03bd93fa1c0b420a0d1f))
* HFURB-3979 update the cards to be more accessible ([#118](https://github.com/communitiesuk/hfu-share-webapp/issues/118)) ([77331df](https://github.com/communitiesuk/hfu-share-webapp/commit/77331df5a22662af3be78b441bdd9faea24f42de))
* HFURB-4045 - add browser test for data downloads ([#121](https://github.com/communitiesuk/hfu-share-webapp/issues/121)) ([f874464](https://github.com/communitiesuk/hfu-share-webapp/commit/f8744649cd42e9c1a0ae309bed7ce054c7bfc56f))
* hide browser test local authority records from other users ([#130](https://github.com/communitiesuk/hfu-share-webapp/issues/130)) ([cae211f](https://github.com/communitiesuk/hfu-share-webapp/commit/cae211f9e87ca3aa2305b2b52a21ace05db7db82))
* Primary accomodation/host action ([#138](https://github.com/communitiesuk/hfu-share-webapp/issues/138)) ([2b697c8](https://github.com/communitiesuk/hfu-share-webapp/commit/2b697c8b931a6f5d439d1ebac85357b955e1f4df))
* seed browser test data before CI browser test runs ([#134](https://github.com/communitiesuk/hfu-share-webapp/issues/134)) ([0e9ead3](https://github.com/communitiesuk/hfu-share-webapp/commit/0e9ead385bba060c6150ef4eaf49e7ba8fa125ba))
* show real local authorities to browser test users in reassignment ([#131](https://github.com/communitiesuk/hfu-share-webapp/issues/131)) ([7ed4582](https://github.com/communitiesuk/hfu-share-webapp/commit/7ed458293ae35f92518b3e9a9b5e33553cfd4d8a))


### Bug Fixes

* add visually hidden text to enhance accessibility for various buttons and links ([#101](https://github.com/communitiesuk/hfu-share-webapp/issues/101)) ([b58d1e7](https://github.com/communitiesuk/hfu-share-webapp/commit/b58d1e716de43bd64d7520662a1e95e9fd11d6b8))
* browser test workflow secrets and cleanup ([#142](https://github.com/communitiesuk/hfu-share-webapp/issues/142)) ([0b94d69](https://github.com/communitiesuk/hfu-share-webapp/commit/0b94d6982272dc21eb3d75dbaf4e50df20265961))
* browser tests look within main by default ([#135](https://github.com/communitiesuk/hfu-share-webapp/issues/135)) ([95b1637](https://github.com/communitiesuk/hfu-share-webapp/commit/95b16377a4d7b60db7c2934e30fa4c3a526f66e4))
* HFURB-3279 Add readonly fields to the user admin detail view ([#125](https://github.com/communitiesuk/hfu-share-webapp/issues/125)) ([796e73f](https://github.com/communitiesuk/hfu-share-webapp/commit/796e73f6ea461be1cb9c39639ebf9a49a47e0513))
* HFURB-3993 - add open in a new tab to external links ([#106](https://github.com/communitiesuk/hfu-share-webapp/issues/106)) ([ba8fb7f](https://github.com/communitiesuk/hfu-share-webapp/commit/ba8fb7ff46e99c759c98878c269b6c0c56e7f4b4))
* limit accessibility scans to local authority users ([#127](https://github.com/communitiesuk/hfu-share-webapp/issues/127)) ([75c3aa7](https://github.com/communitiesuk/hfu-share-webapp/commit/75c3aa70b49824d92c7380c19d11478726c82962))
* move factory-boy to main dependencies ([#140](https://github.com/communitiesuk/hfu-share-webapp/issues/140)) ([72f1f55](https://github.com/communitiesuk/hfu-share-webapp/commit/72f1f55ff2df559e907e32bc9d2ca22fd6eb3906))
* only use a single build for normal or a11y browser tests ([#123](https://github.com/communitiesuk/hfu-share-webapp/issues/123)) ([18d67e5](https://github.com/communitiesuk/hfu-share-webapp/commit/18d67e59b6cc02b7864a496903b8415c2b8dedef))
* seed browser test data on deploy-triggered browser test runs ([#141](https://github.com/communitiesuk/hfu-share-webapp/issues/141)) ([c7a1c07](https://github.com/communitiesuk/hfu-share-webapp/commit/c7a1c07c9c0517efee4bc97af4c1a7e9ff71aa4e))

## [2.12.0](https://github.com/communitiesuk/hfu-share-webapp/compare/2.11.0...2.12.0) (2026-08-20)


### Features

* add accessibility tests and update browser test workflow ([#102](https://github.com/communitiesuk/hfu-share-webapp/issues/102)) ([eb4ef77](https://github.com/communitiesuk/hfu-share-webapp/commit/eb4ef771dc2ea2b52ceaa815b5d0c66f2e40048a))
* HFURB-3410 enable guest deduplication for LA EAs ([#75](https://github.com/communitiesuk/hfu-share-webapp/issues/75)) ([ef2f550](https://github.com/communitiesuk/hfu-share-webapp/commit/ef2f550500f5c40cd78f2ddac8acab61baf9bdf6))


### Bug Fixes

* change Dockerfile.local to not install dev dependancies ([#113](https://github.com/communitiesuk/hfu-share-webapp/issues/113)) ([6a2968f](https://github.com/communitiesuk/hfu-share-webapp/commit/6a2968f1e7c3c0a63814c859a8f5193866f9c9c1))
* ensure sponsor multi-la calculation excludes duplicate or archived records (HFURB-4062) ([#119](https://github.com/communitiesuk/hfu-share-webapp/issues/119)) ([7f9a92f](https://github.com/communitiesuk/hfu-share-webapp/commit/7f9a92f3a28947384b84e4c979180809e5774d96))

## [2.11.0](https://github.com/communitiesuk/hfu-share-webapp/compare/2.10.0...2.11.0) (2026-08-18)


### Features

* HFURB-3931 updates for GOV.UK Frontend from v5.12 to v6.4 ([#97](https://github.com/communitiesuk/hfu-share-webapp/issues/97)) ([1830632](https://github.com/communitiesuk/hfu-share-webapp/commit/183063214b0083d3e93ba779433c2ac54346983c))
* update browser tests to allow for different users ([#105](https://github.com/communitiesuk/hfu-share-webapp/issues/105)) ([7cf6f21](https://github.com/communitiesuk/hfu-share-webapp/commit/7cf6f21714c366ed920b00c5f11cd7e649b3d814))


### Bug Fixes

* allow the browser test action to be callable ([#98](https://github.com/communitiesuk/hfu-share-webapp/issues/98)) ([4928f8a](https://github.com/communitiesuk/hfu-share-webapp/commit/4928f8ae0875e2842b5c36ba04dcf7fd41044f6b))
* flaky test in  access requests ([#111](https://github.com/communitiesuk/hfu-share-webapp/issues/111)) ([1102134](https://github.com/communitiesuk/hfu-share-webapp/commit/110213408a9e7783f7b0f35c54cbc2df6e673d7e))
* HFURB-3983 improve dev banner contrast ([#107](https://github.com/communitiesuk/hfu-share-webapp/issues/107)) ([a4d85a0](https://github.com/communitiesuk/hfu-share-webapp/commit/a4d85a0f215976b70e2704eab5edb4b4844cac10))
* remove deployment environment inputs ([#112](https://github.com/communitiesuk/hfu-share-webapp/issues/112)) ([d213faa](https://github.com/communitiesuk/hfu-share-webapp/commit/d213faa2ea4be6e8ff5ebf627b06c277d0179830))
* Remove old dedupe code ([#108](https://github.com/communitiesuk/hfu-share-webapp/issues/108)) ([120e42a](https://github.com/communitiesuk/hfu-share-webapp/commit/120e42a871937c2f8f34d1f84c24cd194791551b))
* update table column headers to use visually hidden text for accessibility ([#100](https://github.com/communitiesuk/hfu-share-webapp/issues/100)) ([c420cfa](https://github.com/communitiesuk/hfu-share-webapp/commit/c420cfa9f380d98acdfafb67de22c90cd571513d))

## [2.10.0](https://github.com/communitiesuk/hfu-share-webapp/compare/2.9.0...2.10.0) (2026-08-13)


### Features

* HFURB-1365 - add initial playwright config and tests ([#93](https://github.com/communitiesuk/hfu-share-webapp/issues/93)) ([f7957fd](https://github.com/communitiesuk/hfu-share-webapp/commit/f7957fdd3c38259de7a064625d84cedf4551684c))
* Move login redirect url to session ([#91](https://github.com/communitiesuk/hfu-share-webapp/issues/91)) ([8951d76](https://github.com/communitiesuk/hfu-share-webapp/commit/8951d7684943ec63833ca6f1d24281ed23ead9bf))
* update login template to use heading component for consistency ([#94](https://github.com/communitiesuk/hfu-share-webapp/issues/94)) ([179bf7e](https://github.com/communitiesuk/hfu-share-webapp/commit/179bf7e8687aee53e2537bc63235bb60056db839))


### Bug Fixes

* allow deduplication of records without a date of birth ([#96](https://github.com/communitiesuk/hfu-share-webapp/issues/96)) ([be6dcc3](https://github.com/communitiesuk/hfu-share-webapp/commit/be6dcc38ba6f691661420f522eb40dbd0c86e42f))
* pin localstack to latest version that does not need authentication ([#86](https://github.com/communitiesuk/hfu-share-webapp/issues/86)) ([631f9e3](https://github.com/communitiesuk/hfu-share-webapp/commit/631f9e38c49b9b50f1279e705deb7b46aa18ebd6))

## [2.9.0](https://github.com/communitiesuk/hfu-share-webapp/compare/2.8.0...2.9.0) (2026-08-10)


### Features

* HFURB-2804 update breadcrumb and heading text to align with user access terminology ([#88](https://github.com/communitiesuk/hfu-share-webapp/issues/88)) ([1dc345d](https://github.com/communitiesuk/hfu-share-webapp/commit/1dc345d7d9288e67ffc60b34f5f5167798ae31fe))
* HFURB-4005 - refactor the details pages so they share a template ([#79](https://github.com/communitiesuk/hfu-share-webapp/issues/79)) ([7af914d](https://github.com/communitiesuk/hfu-share-webapp/commit/7af914d51c91f895d18aeb4acbbfe1bf2322111c))
* request access flow content updates (HFURB-1624) ([#84](https://github.com/communitiesuk/hfu-share-webapp/issues/84)) ([c2f7233](https://github.com/communitiesuk/hfu-share-webapp/commit/c2f7233f618c226cca85c1486f4a806564b549c0))


### Bug Fixes

* HFURB-3883 format dates and datetimes from templates ([#78](https://github.com/communitiesuk/hfu-share-webapp/issues/78)) ([2317f61](https://github.com/communitiesuk/hfu-share-webapp/commit/2317f61ef1b2fbf069feb1d26d9520390ea22a6e))
* HFURB-4033 rename 'Application Number' to 'Application number' on the SponsorshipCertificationForm model ([#89](https://github.com/communitiesuk/hfu-share-webapp/issues/89)) ([acb9950](https://github.com/communitiesuk/hfu-share-webapp/commit/acb9950d03db3ecc4d766afd3d5a5a9aaf4e15fb))
* update the safeguarding from JS so that is easier to understand ([#73](https://github.com/communitiesuk/hfu-share-webapp/issues/73)) ([0919a33](https://github.com/communitiesuk/hfu-share-webapp/commit/0919a33f3db89af2f35dd9228d986a9d929b8b0f))

## [2.8.0](https://github.com/communitiesuk/hfu-share-webapp/compare/2.7.0...2.8.0) (2026-08-05)


### Features

* HFURB-3168 implement unassigned accommodation requests tile ([#54](https://github.com/communitiesuk/hfu-share-webapp/issues/54)) ([37192ea](https://github.com/communitiesuk/hfu-share-webapp/commit/37192eaae696a86e2e44023ffb2aa79a1a3a9c6a))
* HFURB-3986 unhide assign to la flow ([#82](https://github.com/communitiesuk/hfu-share-webapp/issues/82)) ([3a15154](https://github.com/communitiesuk/hfu-share-webapp/commit/3a15154b9bf4485cda7be13100c4950075500541))
* remove the LA_HISTORY_TAB_ENABLED variable and its associations in the code ([#81](https://github.com/communitiesuk/hfu-share-webapp/issues/81)) ([8df611f](https://github.com/communitiesuk/hfu-share-webapp/commit/8df611fbc9f015ca9d3b503422330aa640bd22b2))


### Bug Fixes

* update cryptography to address vulnrability ([#80](https://github.com/communitiesuk/hfu-share-webapp/issues/80)) ([19a64c2](https://github.com/communitiesuk/hfu-share-webapp/commit/19a64c2cc7e5fa16b1a66a5a9e4f58fd9802c39d))

## [2.7.0](https://github.com/communitiesuk/hfu-share-webapp/compare/2.6.0...2.7.0) (2026-08-03)


### Features

* adds clear entra identity admin action (HFURB-3980) ([#76](https://github.com/communitiesuk/hfu-share-webapp/issues/76)) ([269148d](https://github.com/communitiesuk/hfu-share-webapp/commit/269148dbd16d4ff5fc7f6a97a23d2b0b756b6f64))


### Bug Fixes

* add logging and a metric to the assign local authority flow ([#69](https://github.com/communitiesuk/hfu-share-webapp/issues/69)) ([4f75a21](https://github.com/communitiesuk/hfu-share-webapp/commit/4f75a211139c986eac31781e2753f9d98b4a4a9a))
* enhance Entra identity linking and error handling in authentication ([#58](https://github.com/communitiesuk/hfu-share-webapp/issues/58)) ([8075ab9](https://github.com/communitiesuk/hfu-share-webapp/commit/8075ab9a668e92213361fe819c07d9e359bae6de))

## [2.6.0](https://github.com/communitiesuk/hfu-share-webapp/compare/2.5.0...2.6.0) (2026-07-30)


### Features

* HFURB-3939 add the ability to unhide unassigned ARs that are hidden ([#66](https://github.com/communitiesuk/hfu-share-webapp/issues/66)) ([db9ccda](https://github.com/communitiesuk/hfu-share-webapp/commit/db9ccda1182e70eba43fa0e849b0e735e98c0a14))
* HFURB-3940 enable the hidden AR filter for the unassigned accommodation requests ([#64](https://github.com/communitiesuk/hfu-share-webapp/issues/64)) ([e49f9f0](https://github.com/communitiesuk/hfu-share-webapp/commit/e49f9f07463c2489fb96e0d0c7c1abb4f0a6425d))
* implement assign_local_authority method and integrate with form ([#62](https://github.com/communitiesuk/hfu-share-webapp/issues/62)) ([c90afcd](https://github.com/communitiesuk/hfu-share-webapp/commit/c90afcdada87f90484dc4c096993a49195162792))
* register deduplication models with auditlog ([#60](https://github.com/communitiesuk/hfu-share-webapp/issues/60)) ([2320e12](https://github.com/communitiesuk/hfu-share-webapp/commit/2320e1217693063d8eef9c8606dd07bc4dc77213))
* success/error banner on assignment flow (HFURB-3392) ([#65](https://github.com/communitiesuk/hfu-share-webapp/issues/65)) ([ee603ff](https://github.com/communitiesuk/hfu-share-webapp/commit/ee603ff05ef4f08710583d56c2a8bb5b9bce2a44))
* used shared model for shared logic ([#67](https://github.com/communitiesuk/hfu-share-webapp/issues/67)) ([a2ecd2d](https://github.com/communitiesuk/hfu-share-webapp/commit/a2ecd2d41b75cb40bb389d24ab98fab868620bee))


### Bug Fixes

* HFURB-2801 store filter panel state in localStorage and remove params from URL ([#57](https://github.com/communitiesuk/hfu-share-webapp/issues/57)) ([a77c58e](https://github.com/communitiesuk/hfu-share-webapp/commit/a77c58e3916b6bbae7f95b3dc0cc047bea2d3971))
* HFURB-3323 make all for the notification banners have the same length ([#48](https://github.com/communitiesuk/hfu-share-webapp/issues/48)) ([7835930](https://github.com/communitiesuk/hfu-share-webapp/commit/7835930a19ff0802e20c7752840bdef098ecd21e))
* hide assign to la flow for now ([#68](https://github.com/communitiesuk/hfu-share-webapp/issues/68)) ([318f1f9](https://github.com/communitiesuk/hfu-share-webapp/commit/318f1f9871231857f20b51ede9293336887970c9))
* remove empty models.py file ([#61](https://github.com/communitiesuk/hfu-share-webapp/issues/61)) ([3bf66a1](https://github.com/communitiesuk/hfu-share-webapp/commit/3bf66a1afe88b184a02ca5ac8dc5e374c329be31))
* update button label from "Continue" to "Assign" ([#63](https://github.com/communitiesuk/hfu-share-webapp/issues/63)) ([6a340e2](https://github.com/communitiesuk/hfu-share-webapp/commit/6a340e2b0571a32956100d4fce7f21524e79e871))

## [2.5.0](https://github.com/communitiesuk/hfu-share-webapp/compare/2.4.0...2.5.0) (2026-07-28)


### Features

* add new table to store hidden unassigned ARs (HFURB-3937) ([#43](https://github.com/communitiesuk/hfu-share-webapp/issues/43)) ([3234e09](https://github.com/communitiesuk/hfu-share-webapp/commit/3234e09456f04394ef67731a358a9312ca152037))
* enable hiding of unassigned ars (HFURB-3938) ([#49](https://github.com/communitiesuk/hfu-share-webapp/issues/49)) ([cbc330a](https://github.com/communitiesuk/hfu-share-webapp/commit/cbc330ac70a4c2307788b054831471f39939f0e8))
* filter out scottish/welsh gov super sponsors from unassigned ARs ([#52](https://github.com/communitiesuk/hfu-share-webapp/issues/52)) ([ae5b909](https://github.com/communitiesuk/hfu-share-webapp/commit/ae5b9097efa3c88065662f98aa76ead0914b1f78))
* HFURB-3387 changes to unmatched ARs list view to reflect new approach ([#42](https://github.com/communitiesuk/hfu-share-webapp/issues/42)) ([4ed051b](https://github.com/communitiesuk/hfu-share-webapp/commit/4ed051b7e34a51464fb6310542571bebadbf1b73))
* HFURB-3389 invalid postcode form ([#51](https://github.com/communitiesuk/hfu-share-webapp/issues/51)) ([6d59acb](https://github.com/communitiesuk/hfu-share-webapp/commit/6d59acb6a24c86fa10d0f613c347c4f5dfb32f6b))


### Bug Fixes

* HFURB-2799 wrap VIR date checker in from group to maintain gap between filters ([#53](https://github.com/communitiesuk/hfu-share-webapp/issues/53)) ([6445d57](https://github.com/communitiesuk/hfu-share-webapp/commit/6445d5781c07b9095c9d7faf7e87b41812c7b658))
* HFURB-2926 create a helper for shared render_postcode function ([#40](https://github.com/communitiesuk/hfu-share-webapp/issues/40)) ([9107bc0](https://github.com/communitiesuk/hfu-share-webapp/commit/9107bc068157f0bb5b02067d3db9009383620b53))
* HFURB-3305 - pin docker images to a SHA to verify the version installed ([#47](https://github.com/communitiesuk/hfu-share-webapp/issues/47)) ([966660e](https://github.com/communitiesuk/hfu-share-webapp/commit/966660e9ee79260d77a16fa4e4c22580ecd08668))
* page titles need setting on few apps ([#56](https://github.com/communitiesuk/hfu-share-webapp/issues/56)) ([91c2aa5](https://github.com/communitiesuk/hfu-share-webapp/commit/91c2aa5f884ffe97d2a35662f5b4bc7a2eace278))
* spacing around the header ([#50](https://github.com/communitiesuk/hfu-share-webapp/issues/50)) ([bbd07fa](https://github.com/communitiesuk/hfu-share-webapp/commit/bbd07faf32255a9636cb7087a69b8b478a63e6b1))
* update breadcrumb text unassigned accommodation requests pages ([#55](https://github.com/communitiesuk/hfu-share-webapp/issues/55)) ([7bc1a3a](https://github.com/communitiesuk/hfu-share-webapp/commit/7bc1a3a7ac0412ce1c37aef12f418d9bcb7dce39))

## [2.4.0](https://github.com/communitiesuk/hfu-share-webapp/compare/2.3.0...2.4.0) (2026-07-23)


### Features

* available links context processor and update nav ([#38](https://github.com/communitiesuk/hfu-share-webapp/issues/38)) ([9683aec](https://github.com/communitiesuk/hfu-share-webapp/commit/9683aeca787c50715bf8182a8aafec9b3c4cb146))
* mount deduplication app at /deduplication and consolidate its urls ([#39](https://github.com/communitiesuk/hfu-share-webapp/issues/39)) ([75bd059](https://github.com/communitiesuk/hfu-share-webapp/commit/75bd059b9b1f11d8cf45fbc5798faca32f2e4264))


### Bug Fixes

* HFURB-2797 horizontal margins across pages consistency ([#30](https://github.com/communitiesuk/hfu-share-webapp/issues/30)) ([d59623f](https://github.com/communitiesuk/hfu-share-webapp/commit/d59623f5f726ab542add8ed0d3bb5a07e11600d7))
* HFURB-2797++ move includes to the right position in two base templates ([#34](https://github.com/communitiesuk/hfu-share-webapp/issues/34)) ([dc074c2](https://github.com/communitiesuk/hfu-share-webapp/commit/dc074c21cc968954ecbdf3cc7c40e96466510bcf))
* HFURB-3322 make the page layouts use the grid classes rather than override ([#37](https://github.com/communitiesuk/hfu-share-webapp/issues/37)) ([f01479a](https://github.com/communitiesuk/hfu-share-webapp/commit/f01479a8a0fa078c5466eb6a3652d97bfba0578a))
* make some minor improvements to the service navigation ([#32](https://github.com/communitiesuk/hfu-share-webapp/issues/32)) ([8c3f3bb](https://github.com/communitiesuk/hfu-share-webapp/commit/8c3f3bb94d23ce019ed43ec69b6c8d1960023833))
* remove redundant margin classes from accessibility and cookies templates ([#41](https://github.com/communitiesuk/hfu-share-webapp/issues/41)) ([5da614c](https://github.com/communitiesuk/hfu-share-webapp/commit/5da614c96b391ff50f43804a3c27e34b8bb4d744))
* remove redundant margin-top classes from various templates ([#33](https://github.com/communitiesuk/hfu-share-webapp/issues/33)) ([35e2e14](https://github.com/communitiesuk/hfu-share-webapp/commit/35e2e14f60478fa3c311d9b16c529f83681057b9))
* update guest filter to handle trailing white space (HFURB-2458) ([#36](https://github.com/communitiesuk/hfu-share-webapp/issues/36)) ([2fefa48](https://github.com/communitiesuk/hfu-share-webapp/commit/2fefa4812fca129076d079be123d81d10adcc4d7))
* update style on some links ([#35](https://github.com/communitiesuk/hfu-share-webapp/issues/35)) ([2d1d125](https://github.com/communitiesuk/hfu-share-webapp/commit/2d1d1250e46359cd929f0ecff3f33f00b7ea976c))

## [2.3.0](https://github.com/communitiesuk/hfu-share-webapp/compare/2.2.0...2.3.0) (2026-07-21)


### Features

* add error handling for non-principal records in deduplication process ([#23](https://github.com/communitiesuk/hfu-share-webapp/issues/23)) ([3328f90](https://github.com/communitiesuk/hfu-share-webapp/commit/3328f900fd02c3dca6e01856ae6f906b706c4790))
* add new django admin action to update guest titles (HFURB-2458) ([#12](https://github.com/communitiesuk/hfu-share-webapp/issues/12)) ([645563c](https://github.com/communitiesuk/hfu-share-webapp/commit/645563c76dc158de6065ef14f79f30b13d10416b))
* HFURB-2611 Handle file attachments from GOV.UK Forms ([#18](https://github.com/communitiesuk/hfu-share-webapp/issues/18)) ([70e41ac](https://github.com/communitiesuk/hfu-share-webapp/commit/70e41aceabad3bb33679c5d586c50e2089f1cca0))
* HFURB-3081 update footer to use the correct GOV.UK Footer design ([#26](https://github.com/communitiesuk/hfu-share-webapp/issues/26)) ([0f72876](https://github.com/communitiesuk/hfu-share-webapp/commit/0f728766785c97750e4c4cc2c107456d87761c1f))
* HFURB-3377 allow appropriate admin users to access the actions tab for accommodation, guests and sponsors and to undo dedupe ([#15](https://github.com/communitiesuk/hfu-share-webapp/issues/15)) ([6284e78](https://github.com/communitiesuk/hfu-share-webapp/commit/6284e78a847df6b97e17952ca5e80a5541e96681))
* HFURB-3870 undo dedupe now archives records instead of deleting ([#16](https://github.com/communitiesuk/hfu-share-webapp/issues/16)) ([a7316ba](https://github.com/communitiesuk/hfu-share-webapp/commit/a7316ba5869a3d76b9704767b08e8f37c5ff56f8))
* HFURB-3871 hide archived records from views ([#17](https://github.com/communitiesuk/hfu-share-webapp/issues/17)) ([e3bd0e4](https://github.com/communitiesuk/hfu-share-webapp/commit/e3bd0e4451d320449e4015f7af7fb1c849d82d13))
* show archived records in admin ([#20](https://github.com/communitiesuk/hfu-share-webapp/issues/20)) ([98a5857](https://github.com/communitiesuk/hfu-share-webapp/commit/98a5857b64736b35718c0996b4d12b5a5f45a01f))
* update content for deduplication journey ([#22](https://github.com/communitiesuk/hfu-share-webapp/issues/22)) ([b0eb95d](https://github.com/communitiesuk/hfu-share-webapp/commit/b0eb95d3d1713b260b5f56b96fd2c7a7403a6626))
* update UAMs list view content (HFURB-3003) ([#28](https://github.com/communitiesuk/hfu-share-webapp/issues/28)) ([6f584f8](https://github.com/communitiesuk/hfu-share-webapp/commit/6f584f8cca30712ee8e21d5947bbf83c9b659555))


### Bug Fixes

* add ltla and ultla filters to the accomodation model ([5bbff85](https://github.com/communitiesuk/hfu-share-webapp/commit/5bbff8568d9668d33a3b43ef07212fba53f092c5))
* add test for the accomodations filters ([#11](https://github.com/communitiesuk/hfu-share-webapp/issues/11)) ([5bbff85](https://github.com/communitiesuk/hfu-share-webapp/commit/5bbff8568d9668d33a3b43ef07212fba53f092c5))
* HFURB-3313 add method to escape invalid starting characters in CSV ([#29](https://github.com/communitiesuk/hfu-share-webapp/issues/29)) ([f989650](https://github.com/communitiesuk/hfu-share-webapp/commit/f9896505bf7980c98219446b2f56d82c5f31a200))
* HFURB-3376 add undo dedupe message back ([#13](https://github.com/communitiesuk/hfu-share-webapp/issues/13)) ([535cbd6](https://github.com/communitiesuk/hfu-share-webapp/commit/535cbd6e218361d31de0df13421d74c464e62d6d))
* Include link to release notes in slack release notifications [HFURB-2233] ([#24](https://github.com/communitiesuk/hfu-share-webapp/issues/24)) ([8e871e3](https://github.com/communitiesuk/hfu-share-webapp/commit/8e871e3aef41b5485f0b36218206f3e497906f02))
* Replace trust authentication with password authentication [HFURB-3858] ([#27](https://github.com/communitiesuk/hfu-share-webapp/issues/27)) ([f59b873](https://github.com/communitiesuk/hfu-share-webapp/commit/f59b873c59484a67a9a676ea3ff3f28e380abe98))
* update the test files ([5bbff85](https://github.com/communitiesuk/hfu-share-webapp/commit/5bbff8568d9668d33a3b43ef07212fba53f092c5))

## [2.2.0](https://github.com/communitiesuk/hfu-share-webapp/compare/2.1.1...2.2.0) (2026-07-09)


### Features

* HFURB-3869 add archived fields to duplicate groups and related models ([#7](https://github.com/communitiesuk/hfu-share-webapp/issues/7)) ([078d882](https://github.com/communitiesuk/hfu-share-webapp/commit/078d882c75a78213601684f3ed0b22d30576a864))


### Bug Fixes

* dedupe readonly field html escaping ([#2](https://github.com/communitiesuk/hfu-share-webapp/issues/2)) ([3ebe0ac](https://github.com/communitiesuk/hfu-share-webapp/commit/3ebe0acf53c78a826b9a9c7ed366825df0b90654))
* fix lock file ([#5](https://github.com/communitiesuk/hfu-share-webapp/issues/5)) ([349a876](https://github.com/communitiesuk/hfu-share-webapp/commit/349a8764c32f0b9b46cfb58ad21860192e7e1efe))
* HFURB-2778 dropdown filter bug selecting arrow ([#10](https://github.com/communitiesuk/hfu-share-webapp/issues/10)) ([ef23b4f](https://github.com/communitiesuk/hfu-share-webapp/commit/ef23b4fa0d209ca5083ccd444d73ca81133a26e2))
* update unique application numbers in visa application flaky tests ([#9](https://github.com/communitiesuk/hfu-share-webapp/issues/9)) ([a8753e0](https://github.com/communitiesuk/hfu-share-webapp/commit/a8753e0c4e275a5ca797a0886331ca9fca5157d1))


### Documentation

* update links to local dev server in README ([#6](https://github.com/communitiesuk/hfu-share-webapp/issues/6)) ([888cd7b](https://github.com/communitiesuk/hfu-share-webapp/commit/888cd7b54bfa07e5e087491d70adf3a0fabb6dff))

## [2.1.1](https://github.com/communitiesuk/hfu-share-webapp/compare/2.1.1) (2026-07-07)

### Bug Fixes

For changelog entries prior to 2.0.2 see https://github.com/communitiesuk/hfu-case-management-webapp.
