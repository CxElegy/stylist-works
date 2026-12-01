/* 人物の切り抜き（背景を消した画像）。12K のトップで使う。元の写真のパス → 切り抜き。
   作り方：BiRefNet で背景を消し、人物の外側の余白を切りつめた。cutBottom は、元の写真で体が下の端で切れているもの */
window.CUTOUTS = {
 "images/works/personal-01.jpg": {
  "src": "images/cutout/personal-01.webp",
  "w": 800,
  "h": 1085,
  "cutBottom": false
 },
 "images/works/personal-04.jpg": {
  "src": "images/cutout/personal-04.webp",
  "w": 937,
  "h": 1300,
  "cutBottom": true
 },
 "images/pages/biteki-best-answer-03.jpg": {
  "src": "images/cutout/biteki-best-answer-03.webp",
  "w": 533,
  "h": 859,
  "cutBottom": true
 },
 "images/tumblr/01-uniqlo-01.jpg": {
  "src": "images/cutout/01-uniqlo-01.webp",
  "w": 710,
  "h": 1300,
  "cutBottom": true
 },
 "images/tumblr/01-uniqlo-04.jpg": {
  "src": "images/cutout/01-uniqlo-04.webp",
  "w": 902,
  "h": 1300,
  "cutBottom": true
 },
 "images/tumblr/01-uniqlo-10.jpg": {
  "src": "images/cutout/01-uniqlo-10.webp",
  "w": 450,
  "h": 1300,
  "cutBottom": false
 },
 "images/tumblr/05-uniqlo-2-02.jpg": {
  "src": "images/cutout/05-uniqlo-2-02.webp",
  "w": 819,
  "h": 1300,
  "cutBottom": false
 },
 "images/tumblr/05-uniqlo-2-01.jpg": {
  "src": "images/cutout/05-uniqlo-2-01.webp",
  "w": 449,
  "h": 1300,
  "cutBottom": false
 },
 "images/tumblr/07-global-work-01.jpg": {
  "src": "images/cutout/07-global-work-01.webp",
  "w": 553,
  "h": 1300,
  "cutBottom": false
 },
 "images/tumblr/07-global-work-02.jpg": {
  "src": "images/cutout/07-global-work-02.webp",
  "w": 786,
  "h": 1300,
  "cutBottom": false
 },
 "images/tumblr/04-elura-06.jpg": {
  "src": "images/cutout/04-elura-06.webp",
  "w": 455,
  "h": 911,
  "cutBottom": true
 },
 "images/works/glow-lesson-1b.jpg": {
  "src": "images/cutout/glow-lesson-1b.webp",
  "w": 153,
  "h": 492,
  "cutBottom": false
 },
 "images/tumblr/03-mi-mollet-01.jpg": {
  "src": "images/cutout/03-mi-mollet-01.webp",
  "w": 366,
  "h": 1171,
  "cutBottom": false
 },
 "images/tumblr/04-elura-07.jpg": {
  "src": "images/cutout/04-elura-07.webp",
  "w": 320,
  "h": 845,
  "cutBottom": true
 },
 "images/tumblr/06-kids-04.jpg": {
  "src": "images/cutout/06-kids-04.webp",
  "w": 567,
  "h": 1139,
  "cutBottom": false
 },
 "images/tumblr/06-kids-06.jpg": {
  "src": "images/cutout/06-kids-06.webp",
  "w": 536,
  "h": 1146,
  "cutBottom": false
 },
 "images/tumblr/06-kids-08.jpg": {
  "src": "images/cutout/06-kids-08.webp",
  "w": 489,
  "h": 1210,
  "cutBottom": false
 },
 "images/tumblr/06-kids-09.jpg": {
  "src": "images/cutout/06-kids-09.webp",
  "w": 847,
  "h": 1260,
  "cutBottom": true
 },
 "images/tumblr/06-kids-10.jpg": {
  "src": "images/cutout/06-kids-10.webp",
  "w": 946,
  "h": 1124,
  "cutBottom": false
 },
 "images/works/personal-09.jpg": {
  "src": "images/cutout/personal-09.webp",
  "w": 437,
  "h": 1123,
  "cutBottom": false
 },
 "images/tumblr/08-test-shoot-07.jpg": {
  "src": "images/cutout/08-test-shoot-07.webp",
  "w": 754,
  "h": 1300,
  "cutBottom": true
 },
 "images/tumblr/08-test-shoot-04.jpg": {
  "src": "images/cutout/08-test-shoot-04.webp",
  "w": 382,
  "h": 929,
  "cutBottom": true
 }
};
