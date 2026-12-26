// Display limits above/below for common operators
#show math.sum: math.limits
#show math.product: math.limits
#show math.integral: math.limits.with(inline: false)

// Redefine operators with limits: true
#let lim = math.op("lim", limits: true)
#let limsup = math.op("lim sup", limits: true)
#let liminf = math.op("lim inf", limits: true)
#let max = math.op("max", limits: true)
#let min = math.op("min", limits: true)
#let sup = math.op("sup", limits: true)
#let inf = math.op("inf", limits: true)

// Mise en page proche du PDF de l'élève : A4 sur deux colonnes
#set page(
  paper: "a4",
  margin: (x: 1cm, y: 1.5cm),
  columns: 2,
  // Filet vertical entre les deux colonnes (hauteur = zone de texte)
  background: place(center + horizon, line(
    angle: 90deg,
    length: 100% - 3cm,
    stroke: 0.3pt + luma(75%)
  )),
  // Badge du niveau puis titre de la fiche à gauche (notions et catégorie, ou
  // titre libre, ADR 0041), pour retrouver la fiche d'une feuille imprimée ;
  // numéro de page au centre ; gidouille + « chiph.re » à droite à partir de la
  // page 2 (la page 1 a le QR de l'en-tête)
  footer: context [
    #set text(size: 9pt, fill: gray)
    #grid(
      columns: (1fr, auto, 1fr),
      column-gutter: 1em,
      // Centré en hauteur : le badge ne décale ni le titre ni « n / N »
      align: (left + horizon, center + horizon, right + horizon),
      [Suites géométriques · Grands classiques],
      counter(page).display("1 / 1", both: true),
      if counter(page).get().first() > 1 [#box(height: 0.9em, baseline: 0.1em, image(bytes("<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 10 10\"><title>Gidouille</title><path d=\"M5 5L5.018 4.999L5.036 4.995L5.054 4.989L5.071 4.98L5.086 4.969L5.101 4.956L5.114 4.941L5.125 4.924L5.135 4.905L5.142 4.885L5.148 4.863L5.151 4.84L5.151 4.816L5.149 4.791L5.144 4.766L5.136 4.74L5.125 4.715L5.112 4.69L5.095 4.665L5.076 4.641L5.054 4.619L5.03 4.598L5.002 4.578L4.972 4.561L4.94 4.546L4.906 4.533L4.869 4.523L4.831 4.515L4.791 4.511L4.75 4.51L4.708 4.512L4.665 4.518L4.622 4.528L4.578 4.541L4.535 4.558L4.491 4.579L4.449 4.604L4.408 4.633L4.368 4.665L4.33 4.702L4.294 4.742L4.261 4.785L4.23 4.832L4.202 4.882L4.178 4.935L4.157 4.991L4.14 5.05L4.127 5.11L4.118 5.173L4.115 5.237L4.115 5.303L4.121 5.369L4.132 5.437L4.148 5.504L4.169 5.571L4.195 5.638L4.227 5.703L4.264 5.767L4.306 5.83L4.353 5.89L4.406 5.947L4.463 6.002L4.525 6.053L4.591 6.1L4.662 6.143L4.736 6.181L4.814 6.214L4.896 6.242L4.98 6.265L5.067 6.282L5.156 6.292L5.247 6.297L5.34 6.295L5.433 6.286L5.526 6.27L5.62 6.248L5.712 6.219L5.804 6.183L5.894 6.14L5.981 6.09L6.066 6.033L6.148 5.97L6.226 5.901L6.3 5.825L6.369 5.744L6.434 5.656L6.492 5.564L6.544 5.466L6.59 5.364L6.63 5.258L6.662 5.148L6.686 5.035L6.703 4.92L6.712 4.802L6.713 4.683L6.705 4.562L6.688 4.442L6.663 4.321L6.63 4.202L6.588 4.083L6.537 3.967L6.478 3.854L6.41 3.744L6.334 3.638L6.25 3.536L6.159 3.44L6.06 3.349L5.954 3.265L5.841 3.187L5.723 3.117L5.598 3.055L5.469 3.001L5.335 2.956L5.197 2.919L5.055 2.892L4.911 2.875L4.765 2.868L4.617 2.871L4.469 2.884L4.32 2.908L4.173 2.942L4.027 2.986L3.883 3.041L3.742 3.106L3.605 3.182L3.472 3.267L3.345 3.362L3.224 3.467L3.109 3.58L3.001 3.702L2.901 3.832L2.81 3.97L2.728 4.114L2.656 4.265L2.593 4.422L2.542 4.584L2.501 4.751L2.471 4.921L2.453 5.093L2.447 5.268L2.453 5.444L2.472 5.621L2.502 5.797L2.545 5.972L2.601 6.144L2.668 6.314L2.747 6.48L2.839 6.64L2.942 6.796L3.055 6.945L3.18 7.086L3.315 7.22L3.46 7.344L3.614 7.46L3.777 7.565L3.947 7.659L4.125 7.742L4.309 7.813L4.499 7.872L4.693 7.917L4.892 7.95L5.093 7.969L5.297 7.974L5.501 7.965L5.706 7.941L5.91 7.904L6.112 7.853L6.311 7.787L6.507 7.707L6.697 7.614L6.882 7.507L7.06 7.387L7.231 7.254L7.393 7.11L7.545 6.953L7.688 6.786L7.819 6.608L7.938 6.42L8.045 6.224L8.138 6.02L8.218 5.808L8.284 5.591L8.335 5.368L8.37 5.141L8.391 4.911L8.395 4.679L8.383 4.446L8.356 4.213L8.312 3.981L8.252 3.752L8.176 3.526L8.085 3.304L7.978 3.088L7.855 2.879L7.718 2.678L7.567 2.486L7.403 2.303L7.225 2.132L7.035 1.972L6.833 1.825L6.621 1.691L6.399 1.571L6.169 1.467L5.93 1.377L5.685 1.305L5.434 1.248L5.179 1.209L4.92 1.188L4.659 1.184L4.398 1.197L4.136 1.229L3.877 1.279L3.62 1.347L3.367 1.433L3.119 1.536L2.878 1.656L2.645 1.794L2.42 1.947L2.206 2.117L2.003 2.301L1.812 2.5L1.634 2.712L1.47 2.937L1.322 3.174L1.189 3.421L1.073 3.678L0.975 3.944L0.894 4.217L0.832 4.496L0.789 4.779L0.766 5.067L0.762 5.356L0.777 5.646L0.813 5.936L0.869 6.224L0.945 6.508L1.04 6.788L1.155 7.062L1.288 7.328L1.44 7.586\" fill=\"none\" stroke=\"#fc8f1b\" stroke-width=\"0.846\" stroke-linecap=\"round\" stroke-linejoin=\"round\"/></svg>"), format: "svg", height: 100%))#h(0.3em)chiph.re]
    )
  ]
)

#set text(font: "New Computer Modern", size: 10pt, lang: "en")
#set par(justify: true)
#set heading(numbering: none)

// Espacement des listes et respiration entre exercices
#set enum(spacing: 1.5em, tight: false)
#set list(spacing: 1.5em, tight: false)
#set block(spacing: 1.8em)

// En-tête sur toute la largeur, au-dessus des deux colonnes.
// Le fond blanc masque le filet vertical derrière le bandeau.
#place(top + center, scope: "parent", float: true)[
  #block(width: 100%, fill: white, inset: (bottom: 6pt), below: 1.2em)[
    // Première ligne, trois colonnes de même largeur sur les côtés : badge du
    // niveau à gauche, titre au CENTRE DE LA PAGE, QR du site à droite
    // (« chiph.re » dessous). Dessous le titre, en petit gris : la catégorie d'un
    // titre composé ; rien sous un titre libre (ADR 0041). Titre = branche commune
    // des notions : les notions entre les deux.
    #grid(
      columns: (1fr, 3fr, 1fr),
      column-gutter: 0.5em,
      align: (left + horizon, center + horizon, right + horizon),
      [],
      [#text(size: 1.5em, weight: "bold")[Suites géométriques · Grands classiques]],
      [#box[#align(center)[#image(bytes("<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 37 37\"><title>QR code vers https://www.chiph.re</title><rect width=\"37\" height=\"37\" fill=\"#ffffff\"/><path d=\"M12.5 4H12.5a0.5 0.5 0 0 1 0.5 0.5V5H12V4.5a0.5 0.5 0 0 1 0.5 -0.5ZM14.5 4H15V5H14V4.5a0.5 0.5 0 0 1 0.5 -0.5ZM15 4H15.5a0.5 0.5 0 0 1 0.5 0.5V5H15V4ZM20.5 4H20.5a0.5 0.5 0 0 1 0.5 0.5V5H20V4.5a0.5 0.5 0 0 1 0.5 -0.5ZM22.5 4H22.5a0.5 0.5 0 0 1 0.5 0.5V4.5a0.5 0.5 0 0 1 -0.5 0.5H22.5a0.5 0.5 0 0 1 -0.5 -0.5V4.5a0.5 0.5 0 0 1 0.5 -0.5ZM24.5 4H24.5a0.5 0.5 0 0 1 0.5 0.5V4.5a0.5 0.5 0 0 1 -0.5 0.5H24.5a0.5 0.5 0 0 1 -0.5 -0.5V4.5a0.5 0.5 0 0 1 0.5 -0.5ZM12 5H13V6H12V5ZM14 5H15V6H14.5a0.5 0.5 0 0 1 -0.5 -0.5V5ZM15 5H16V6H15V5ZM16 5H16.5a0.5 0.5 0 0 1 0.5 0.5V6H16V5ZM20 5H21V6H20V5ZM21 5H21.5a0.5 0.5 0 0 1 0.5 0.5V5.5a0.5 0.5 0 0 1 -0.5 0.5H21V5ZM23.5 5H23.5a0.5 0.5 0 0 1 0.5 0.5V6H23V5.5a0.5 0.5 0 0 1 0.5 -0.5ZM12 6H13V7H12.5a0.5 0.5 0 0 1 -0.5 -0.5V6ZM13 6H13.5a0.5 0.5 0 0 1 0.5 0.5V7H13V6ZM15 6H16V7H15.5a0.5 0.5 0 0 1 -0.5 -0.5V6ZM16 6H17V7H16V6ZM17 6H17.5a0.5 0.5 0 0 1 0.5 0.5V7H17V6ZM19.5 6H20V7H19.5a0.5 0.5 0 0 1 -0.5 -0.5V6.5a0.5 0.5 0 0 1 0.5 -0.5ZM20 6H21V6.5a0.5 0.5 0 0 1 -0.5 0.5H20V6ZM23 6H24V7H23V6ZM24 6H24.5a0.5 0.5 0 0 1 0.5 0.5V7H24V6ZM13 7H14V7.5a0.5 0.5 0 0 1 -0.5 0.5H13.5a0.5 0.5 0 0 1 -0.5 -0.5V7ZM16 7H17V8H16.5a0.5 0.5 0 0 1 -0.5 -0.5V7ZM17 7H18V8H17V7ZM18 7H18.5a0.5 0.5 0 0 1 0.5 0.5V8H18V7ZM21.5 7H22V8H21.5a0.5 0.5 0 0 1 -0.5 -0.5V7.5a0.5 0.5 0 0 1 0.5 -0.5ZM22 7H23V8H22V7ZM23 7H24V8H23V7ZM24 7H25V8H24V7ZM15.5 8H15.5a0.5 0.5 0 0 1 0.5 0.5V8.5a0.5 0.5 0 0 1 -0.5 0.5H15.5a0.5 0.5 0 0 1 -0.5 -0.5V8.5a0.5 0.5 0 0 1 0.5 -0.5ZM17 8H18V9H17.5a0.5 0.5 0 0 1 -0.5 -0.5V8ZM18 8H19V9H18V8ZM20.5 8H20.5a0.5 0.5 0 0 1 0.5 0.5V9H20V8.5a0.5 0.5 0 0 1 0.5 -0.5ZM22 8H23V9H22V8ZM23 8H24V9H23V8ZM24 8H25V9H24V8ZM12.5 9H12.5a0.5 0.5 0 0 1 0.5 0.5V10H12V9.5a0.5 0.5 0 0 1 0.5 -0.5ZM14.5 9H14.5a0.5 0.5 0 0 1 0.5 0.5V10H14V9.5a0.5 0.5 0 0 1 0.5 -0.5ZM16.5 9H16.5a0.5 0.5 0 0 1 0.5 0.5V10H16V9.5a0.5 0.5 0 0 1 0.5 -0.5ZM18 9H19V10H18V9ZM19 9H20V10H19V9ZM20 9H21V10H20V9ZM22 9H23V10H22V9ZM24 9H25V10H24V9ZM12 10H13V11H12V10ZM14 10H15V10.5a0.5 0.5 0 0 1 -0.5 0.5H14.5a0.5 0.5 0 0 1 -0.5 -0.5V10ZM16 10H17V11H16V10ZM18 10H19V11H18V10ZM20 10H21V11H20V10ZM22 10H23V10.5a0.5 0.5 0 0 1 -0.5 0.5H22.5a0.5 0.5 0 0 1 -0.5 -0.5V10ZM24 10H25V11H24V10ZM12 11H13V12H12V11ZM13 11H13.5a0.5 0.5 0 0 1 0.5 0.5V11.5a0.5 0.5 0 0 1 -0.5 0.5H13V11ZM16 11H17V12H16V11ZM18 11H19V12H18.5a0.5 0.5 0 0 1 -0.5 -0.5V11ZM19 11H20V12H19V11ZM20 11H21V12H20V11ZM23.5 11H24V12H23.5a0.5 0.5 0 0 1 -0.5 -0.5V11.5a0.5 0.5 0 0 1 0.5 -0.5ZM24 11H25V12H24V11ZM6.5 12H7V13H6.5a0.5 0.5 0 0 1 -0.5 -0.5V12.5a0.5 0.5 0 0 1 0.5 -0.5ZM7 12H8V13H7V12ZM8 12H8.5a0.5 0.5 0 0 1 0.5 0.5V13H8V12ZM10.5 12H10.5a0.5 0.5 0 0 1 0.5 0.5V12.5a0.5 0.5 0 0 1 -0.5 0.5H10.5a0.5 0.5 0 0 1 -0.5 -0.5V12.5a0.5 0.5 0 0 1 0.5 -0.5ZM12 12H13V12.5a0.5 0.5 0 0 1 -0.5 0.5H12.5a0.5 0.5 0 0 1 -0.5 -0.5V12ZM15.5 12H16V13H15V12.5a0.5 0.5 0 0 1 0.5 -0.5ZM16 12H17V13H16V12ZM17 12H17.5a0.5 0.5 0 0 1 0.5 0.5V12.5a0.5 0.5 0 0 1 -0.5 0.5H17V12ZM19 12H20V13H19V12ZM20 12H21V13H20V12ZM22.5 12H22.5a0.5 0.5 0 0 1 0.5 0.5V12.5a0.5 0.5 0 0 1 -0.5 0.5H22.5a0.5 0.5 0 0 1 -0.5 -0.5V12.5a0.5 0.5 0 0 1 0.5 -0.5ZM24 12H25V13H24.5a0.5 0.5 0 0 1 -0.5 -0.5V12ZM25 12H26V13H25V12ZM26 12H27V13H26V12ZM27 12H27.5a0.5 0.5 0 0 1 0.5 0.5V13H27V12ZM30.5 12H31V13H30V12.5a0.5 0.5 0 0 1 0.5 -0.5ZM31 12H32V13H31V12ZM32 12H32.5a0.5 0.5 0 0 1 0.5 0.5V13H32V12ZM4.5 13H5V14H4.5a0.5 0.5 0 0 1 -0.5 -0.5V13.5a0.5 0.5 0 0 1 0.5 -0.5ZM5 13H5.5a0.5 0.5 0 0 1 0.5 0.5V13.5a0.5 0.5 0 0 1 -0.5 0.5H5V13ZM7 13H8V14H7V13ZM8 13H9V13.5a0.5 0.5 0 0 1 -0.5 0.5H8V13ZM15 13H16V13.5a0.5 0.5 0 0 1 -0.5 0.5H15.5a0.5 0.5 0 0 1 -0.5 -0.5V13ZM18.5 13H19V14H18.5a0.5 0.5 0 0 1 -0.5 -0.5V13.5a0.5 0.5 0 0 1 0.5 -0.5ZM19 13H20V14H19V13ZM20 13H21V13.5a0.5 0.5 0 0 1 -0.5 0.5H20V13ZM26 13H27V14H26V13ZM27 13H28V14H27V13ZM28 13H28.5a0.5 0.5 0 0 1 0.5 0.5V13.5a0.5 0.5 0 0 1 -0.5 0.5H28V13ZM30 13H31V13.5a0.5 0.5 0 0 1 -0.5 0.5H30.5a0.5 0.5 0 0 1 -0.5 -0.5V13ZM32 13H33V13.5a0.5 0.5 0 0 1 -0.5 0.5H32.5a0.5 0.5 0 0 1 -0.5 -0.5V13ZM6.5 14H7V15H6.5a0.5 0.5 0 0 1 -0.5 -0.5V14.5a0.5 0.5 0 0 1 0.5 -0.5ZM7 14H8V15H7V14ZM9.5 14H10V15H9V14.5a0.5 0.5 0 0 1 0.5 -0.5ZM10 14H10.5a0.5 0.5 0 0 1 0.5 0.5V14.5a0.5 0.5 0 0 1 -0.5 0.5H10V14ZM12.5 14H13V15H12.5a0.5 0.5 0 0 1 -0.5 -0.5V14.5a0.5 0.5 0 0 1 0.5 -0.5ZM13 14H13.5a0.5 0.5 0 0 1 0.5 0.5V15H13V14ZM24.5 14H25V15H24.5a0.5 0.5 0 0 1 -0.5 -0.5V14.5a0.5 0.5 0 0 1 0.5 -0.5ZM25 14H26V15H25V14ZM26 14H27V15H26V14ZM7 15H8V16H7V15ZM8 15H9V16H8V15ZM9 15H10V15.5a0.5 0.5 0 0 1 -0.5 0.5H9V15ZM11.5 15H11.5a0.5 0.5 0 0 1 0.5 0.5V16H11V15.5a0.5 0.5 0 0 1 0.5 -0.5ZM13 15H14V15.5a0.5 0.5 0 0 1 -0.5 0.5H13.5a0.5 0.5 0 0 1 -0.5 -0.5V15ZM25 15H26V16H25V15ZM26 15H27V16H26V15ZM27 15H27.5a0.5 0.5 0 0 1 0.5 0.5V16H27V15ZM29.5 15H29.5a0.5 0.5 0 0 1 0.5 0.5V15.5a0.5 0.5 0 0 1 -0.5 0.5H29.5a0.5 0.5 0 0 1 -0.5 -0.5V15.5a0.5 0.5 0 0 1 0.5 -0.5ZM31.5 15H31.5a0.5 0.5 0 0 1 0.5 0.5V16H31V15.5a0.5 0.5 0 0 1 0.5 -0.5ZM4.5 16H5V17H4V16.5a0.5 0.5 0 0 1 0.5 -0.5ZM5 16H5.5a0.5 0.5 0 0 1 0.5 0.5V17H5V16ZM7 16H8V17H7V16ZM8 16H9V16.5a0.5 0.5 0 0 1 -0.5 0.5H8V16ZM10.5 16H11V17H10.5a0.5 0.5 0 0 1 -0.5 -0.5V16.5a0.5 0.5 0 0 1 0.5 -0.5ZM11 16H12V17H11V16ZM12 16H12.5a0.5 0.5 0 0 1 0.5 0.5V16.5a0.5 0.5 0 0 1 -0.5 0.5H12V16ZM24.5 16H25V17H24V16.5a0.5 0.5 0 0 1 0.5 -0.5ZM25 16H26V17H25V16ZM27 16H28V16.5a0.5 0.5 0 0 1 -0.5 0.5H27.5a0.5 0.5 0 0 1 -0.5 -0.5V16ZM30.5 16H31V17H30.5a0.5 0.5 0 0 1 -0.5 -0.5V16.5a0.5 0.5 0 0 1 0.5 -0.5ZM31 16H32V17H31V16ZM32 16H32.5a0.5 0.5 0 0 1 0.5 0.5V17H32V16ZM4 17H5V18H4V17ZM5 17H6V18H5V17ZM7 17H8V17.5a0.5 0.5 0 0 1 -0.5 0.5H7.5a0.5 0.5 0 0 1 -0.5 -0.5V17ZM9.5 17H9.5a0.5 0.5 0 0 1 0.5 0.5V18H9V17.5a0.5 0.5 0 0 1 0.5 -0.5ZM13.5 17H13.5a0.5 0.5 0 0 1 0.5 0.5V17.5a0.5 0.5 0 0 1 -0.5 0.5H13.5a0.5 0.5 0 0 1 -0.5 -0.5V17.5a0.5 0.5 0 0 1 0.5 -0.5ZM23.5 17H24V18H23.5a0.5 0.5 0 0 1 -0.5 -0.5V17.5a0.5 0.5 0 0 1 0.5 -0.5ZM24 17H25V18H24V17ZM25 17H26V18H25V17ZM26 17H26.5a0.5 0.5 0 0 1 0.5 0.5V17.5a0.5 0.5 0 0 1 -0.5 0.5H26V17ZM28.5 17H29V18H28.5a0.5 0.5 0 0 1 -0.5 -0.5V17.5a0.5 0.5 0 0 1 0.5 -0.5ZM29 17H29.5a0.5 0.5 0 0 1 0.5 0.5V17.5a0.5 0.5 0 0 1 -0.5 0.5H29V17ZM31 17H32V18H31.5a0.5 0.5 0 0 1 -0.5 -0.5V17ZM32 17H33V17.5a0.5 0.5 0 0 1 -0.5 0.5H32V17ZM4 18H5V19H4.5a0.5 0.5 0 0 1 -0.5 -0.5V18ZM5 18H6V19H5V18ZM6 18H6.5a0.5 0.5 0 0 1 0.5 0.5V18.5a0.5 0.5 0 0 1 -0.5 0.5H6V18ZM8.5 18H9V19H8V18.5a0.5 0.5 0 0 1 0.5 -0.5ZM9 18H10V19H9V18ZM10 18H10.5a0.5 0.5 0 0 1 0.5 0.5V18.5a0.5 0.5 0 0 1 -0.5 0.5H10V18ZM24 18H25V19H24V18ZM25 18H26V19H25V18ZM27.5 18H27.5a0.5 0.5 0 0 1 0.5 0.5V18.5a0.5 0.5 0 0 1 -0.5 0.5H27.5a0.5 0.5 0 0 1 -0.5 -0.5V18.5a0.5 0.5 0 0 1 0.5 -0.5ZM8 19H9V20H8V19ZM9 19H10V19.5a0.5 0.5 0 0 1 -0.5 0.5H9V19ZM12.5 19H13V20H12.5a0.5 0.5 0 0 1 -0.5 -0.5V19.5a0.5 0.5 0 0 1 0.5 -0.5ZM13 19H13.5a0.5 0.5 0 0 1 0.5 0.5V19.5a0.5 0.5 0 0 1 -0.5 0.5H13V19ZM23.5 19H24V20H23.5a0.5 0.5 0 0 1 -0.5 -0.5V19.5a0.5 0.5 0 0 1 0.5 -0.5ZM24 19H25V20H24V19ZM25 19H26V20H25V19ZM26 19H26.5a0.5 0.5 0 0 1 0.5 0.5V19.5a0.5 0.5 0 0 1 -0.5 0.5H26V19ZM28.5 19H29V20H28.5a0.5 0.5 0 0 1 -0.5 -0.5V19.5a0.5 0.5 0 0 1 0.5 -0.5ZM29 19H29.5a0.5 0.5 0 0 1 0.5 0.5V20H29V19ZM32.5 19H32.5a0.5 0.5 0 0 1 0.5 0.5V19.5a0.5 0.5 0 0 1 -0.5 0.5H32.5a0.5 0.5 0 0 1 -0.5 -0.5V19.5a0.5 0.5 0 0 1 0.5 -0.5ZM4.5 20H5V21H4V20.5a0.5 0.5 0 0 1 0.5 -0.5ZM5 20H5.5a0.5 0.5 0 0 1 0.5 0.5V20.5a0.5 0.5 0 0 1 -0.5 0.5H5V20ZM7.5 20H8V21H7V20.5a0.5 0.5 0 0 1 0.5 -0.5ZM8 20H9V21H8V20ZM10.5 20H11V21H10.5a0.5 0.5 0 0 1 -0.5 -0.5V20.5a0.5 0.5 0 0 1 0.5 -0.5ZM11 20H11.5a0.5 0.5 0 0 1 0.5 0.5V20.5a0.5 0.5 0 0 1 -0.5 0.5H11V20ZM29 20H30V21H29.5a0.5 0.5 0 0 1 -0.5 -0.5V20ZM30 20H31V21H30V20ZM31 20H31.5a0.5 0.5 0 0 1 0.5 0.5V21H31V20ZM4 21H5V22H4V21ZM7 21H8V22H7.5a0.5 0.5 0 0 1 -0.5 -0.5V21ZM8 21H9V22H8V21ZM13.5 21H13.5a0.5 0.5 0 0 1 0.5 0.5V22H13V21.5a0.5 0.5 0 0 1 0.5 -0.5ZM24.5 21H25V22H24.5a0.5 0.5 0 0 1 -0.5 -0.5V21.5a0.5 0.5 0 0 1 0.5 -0.5ZM25 21H26V22H25V21ZM26 21H26.5a0.5 0.5 0 0 1 0.5 0.5V22H26V21ZM28.5 21H28.5a0.5 0.5 0 0 1 0.5 0.5V22H28V21.5a0.5 0.5 0 0 1 0.5 -0.5ZM30 21H31V22H30.5a0.5 0.5 0 0 1 -0.5 -0.5V21ZM31 21H32V22H31V21ZM32 21H32.5a0.5 0.5 0 0 1 0.5 0.5V21.5a0.5 0.5 0 0 1 -0.5 0.5H32V21ZM4 22H5V23H4V22ZM6.5 22H6.5a0.5 0.5 0 0 1 0.5 0.5V22.5a0.5 0.5 0 0 1 -0.5 0.5H6.5a0.5 0.5 0 0 1 -0.5 -0.5V22.5a0.5 0.5 0 0 1 0.5 -0.5ZM8 22H9V22.5a0.5 0.5 0 0 1 -0.5 0.5H8.5a0.5 0.5 0 0 1 -0.5 -0.5V22ZM10.5 22H11V23H10.5a0.5 0.5 0 0 1 -0.5 -0.5V22.5a0.5 0.5 0 0 1 0.5 -0.5ZM11 22H12V23H11V22ZM12 22H13V23H12V22ZM13 22H14V23H13V22ZM23.5 22H23.5a0.5 0.5 0 0 1 0.5 0.5V23H23V22.5a0.5 0.5 0 0 1 0.5 -0.5ZM26 22H27V23H26V22ZM28 22H29V23H28.5a0.5 0.5 0 0 1 -0.5 -0.5V22ZM29 22H29.5a0.5 0.5 0 0 1 0.5 0.5V23H29V22ZM4 23H5V24H4V23ZM7.5 23H7.5a0.5 0.5 0 0 1 0.5 0.5V24H7V23.5a0.5 0.5 0 0 1 0.5 -0.5ZM11 23H12V24H11V23ZM13 23H14V23.5a0.5 0.5 0 0 1 -0.5 0.5H13.5a0.5 0.5 0 0 1 -0.5 -0.5V23ZM16.5 23H16.5a0.5 0.5 0 0 1 0.5 0.5V24H16V23.5a0.5 0.5 0 0 1 0.5 -0.5ZM20.5 23H21V24H20.5a0.5 0.5 0 0 1 -0.5 -0.5V23.5a0.5 0.5 0 0 1 0.5 -0.5ZM21 23H22V24H21V23ZM22 23H23V24H22V23ZM23 23H24V24H23V23ZM24 23H24.5a0.5 0.5 0 0 1 0.5 0.5V24H24V23ZM26 23H27V24H26V23ZM29 23H30V24H29V23ZM31.5 23H31.5a0.5 0.5 0 0 1 0.5 0.5V23.5a0.5 0.5 0 0 1 -0.5 0.5H31.5a0.5 0.5 0 0 1 -0.5 -0.5V23.5a0.5 0.5 0 0 1 0.5 -0.5ZM4 24H5V24.5a0.5 0.5 0 0 1 -0.5 0.5H4.5a0.5 0.5 0 0 1 -0.5 -0.5V24ZM6.5 24H7V25H6.5a0.5 0.5 0 0 1 -0.5 -0.5V24.5a0.5 0.5 0 0 1 0.5 -0.5ZM7 24H8V25H7V24ZM8 24H8.5a0.5 0.5 0 0 1 0.5 0.5V24.5a0.5 0.5 0 0 1 -0.5 0.5H8V24ZM10.5 24H11V25H10.5a0.5 0.5 0 0 1 -0.5 -0.5V24.5a0.5 0.5 0 0 1 0.5 -0.5ZM11 24H12V24.5a0.5 0.5 0 0 1 -0.5 0.5H11V24ZM14.5 24H14.5a0.5 0.5 0 0 1 0.5 0.5V24.5a0.5 0.5 0 0 1 -0.5 0.5H14.5a0.5 0.5 0 0 1 -0.5 -0.5V24.5a0.5 0.5 0 0 1 0.5 -0.5ZM16 24H17V24.5a0.5 0.5 0 0 1 -0.5 0.5H16.5a0.5 0.5 0 0 1 -0.5 -0.5V24ZM23 24H24V25H23V24ZM24 24H25V25H24V24ZM25 24H26V25H25V24ZM26 24H27V25H26V24ZM27 24H28V25H27V24ZM28 24H29V25H28V24ZM29 24H30V25H29V24ZM30 24H30.5a0.5 0.5 0 0 1 0.5 0.5V24.5a0.5 0.5 0 0 1 -0.5 0.5H30V24ZM12.5 25H12.5a0.5 0.5 0 0 1 0.5 0.5V25.5a0.5 0.5 0 0 1 -0.5 0.5H12.5a0.5 0.5 0 0 1 -0.5 -0.5V25.5a0.5 0.5 0 0 1 0.5 -0.5ZM15.5 25H15.5a0.5 0.5 0 0 1 0.5 0.5V25.5a0.5 0.5 0 0 1 -0.5 0.5H15.5a0.5 0.5 0 0 1 -0.5 -0.5V25.5a0.5 0.5 0 0 1 0.5 -0.5ZM17.5 25H17.5a0.5 0.5 0 0 1 0.5 0.5V26H17V25.5a0.5 0.5 0 0 1 0.5 -0.5ZM19.5 25H19.5a0.5 0.5 0 0 1 0.5 0.5V26H19V25.5a0.5 0.5 0 0 1 0.5 -0.5ZM21.5 25H22V26H21V25.5a0.5 0.5 0 0 1 0.5 -0.5ZM22 25H23V26H22V25ZM23 25H24V26H23V25ZM24 25H25V26H24V25ZM28 25H29V26H28V25ZM29 25H30V25.5a0.5 0.5 0 0 1 -0.5 0.5H29V25ZM31.5 25H32V26H31.5a0.5 0.5 0 0 1 -0.5 -0.5V25.5a0.5 0.5 0 0 1 0.5 -0.5ZM32 25H32.5a0.5 0.5 0 0 1 0.5 0.5V25.5a0.5 0.5 0 0 1 -0.5 0.5H32V25ZM13.5 26H13.5a0.5 0.5 0 0 1 0.5 0.5V26.5a0.5 0.5 0 0 1 -0.5 0.5H13.5a0.5 0.5 0 0 1 -0.5 -0.5V26.5a0.5 0.5 0 0 1 0.5 -0.5ZM16.5 26H17V27H16.5a0.5 0.5 0 0 1 -0.5 -0.5V26.5a0.5 0.5 0 0 1 0.5 -0.5ZM17 26H18V27H17V26ZM18 26H19V27H18V26ZM19 26H20V26.5a0.5 0.5 0 0 1 -0.5 0.5H19V26ZM21 26H22V27H21.5a0.5 0.5 0 0 1 -0.5 -0.5V26ZM22 26H23V27H22V26ZM23 26H24V27H23V26ZM24 26H25V27H24V26ZM26.5 26H26.5a0.5 0.5 0 0 1 0.5 0.5V26.5a0.5 0.5 0 0 1 -0.5 0.5H26.5a0.5 0.5 0 0 1 -0.5 -0.5V26.5a0.5 0.5 0 0 1 0.5 -0.5ZM28 26H29V27H28V26ZM15.5 27H15.5a0.5 0.5 0 0 1 0.5 0.5V27.5a0.5 0.5 0 0 1 -0.5 0.5H15.5a0.5 0.5 0 0 1 -0.5 -0.5V27.5a0.5 0.5 0 0 1 0.5 -0.5ZM17 27H18V28H17V27ZM20.5 27H20.5a0.5 0.5 0 0 1 0.5 0.5V27.5a0.5 0.5 0 0 1 -0.5 0.5H20.5a0.5 0.5 0 0 1 -0.5 -0.5V27.5a0.5 0.5 0 0 1 0.5 -0.5ZM23 27H24V28H23.5a0.5 0.5 0 0 1 -0.5 -0.5V27ZM24 27H25V28H24V27ZM28 27H29V28H28V27ZM29 27H29.5a0.5 0.5 0 0 1 0.5 0.5V28H29V27ZM31.5 27H32V28H31.5a0.5 0.5 0 0 1 -0.5 -0.5V27.5a0.5 0.5 0 0 1 0.5 -0.5ZM32 27H32.5a0.5 0.5 0 0 1 0.5 0.5V28H32V27ZM12.5 28H12.5a0.5 0.5 0 0 1 0.5 0.5V29H12V28.5a0.5 0.5 0 0 1 0.5 -0.5ZM14.5 28H14.5a0.5 0.5 0 0 1 0.5 0.5V29H14V28.5a0.5 0.5 0 0 1 0.5 -0.5ZM17 28H18V29H17V28ZM19.5 28H19.5a0.5 0.5 0 0 1 0.5 0.5V29H19V28.5a0.5 0.5 0 0 1 0.5 -0.5ZM21.5 28H22V29H21V28.5a0.5 0.5 0 0 1 0.5 -0.5ZM22 28H22.5a0.5 0.5 0 0 1 0.5 0.5V29H22V28ZM24 28H25V29H24V28ZM25 28H26V29H25V28ZM26 28H27V29H26V28ZM27 28H28V29H27V28ZM28 28H29V29H28V28ZM29 28H30V29H29V28ZM30 28H30.5a0.5 0.5 0 0 1 0.5 0.5V28.5a0.5 0.5 0 0 1 -0.5 0.5H30V28ZM32 28H33V28.5a0.5 0.5 0 0 1 -0.5 0.5H32.5a0.5 0.5 0 0 1 -0.5 -0.5V28ZM12 29H13V30H12V29ZM13 29H14V30H13V29ZM14 29H15V30H14V29ZM15 29H15.5a0.5 0.5 0 0 1 0.5 0.5V30H15V29ZM17 29H18V30H17.5a0.5 0.5 0 0 1 -0.5 -0.5V29ZM18 29H19V30H18V29ZM19 29H20V29.5a0.5 0.5 0 0 1 -0.5 0.5H19V29ZM21 29H22V30H21V29ZM22 29H23V30H22V29ZM23 29H24V30H23V29ZM24 29H25V30H24V29ZM25 29H26V30H25V29ZM27 29H28V30H27V29ZM12 30H13V31H12.5a0.5 0.5 0 0 1 -0.5 -0.5V30ZM13 30H14V31H13V30ZM14 30H15V31H14V30ZM15 30H16V31H15V30ZM16 30H16.5a0.5 0.5 0 0 1 0.5 0.5V31H16V30ZM18 30H19V31H18V30ZM21 30H22V31H21V30ZM23 30H24V31H23.5a0.5 0.5 0 0 1 -0.5 -0.5V30ZM24 30H25V31H24V30ZM25 30H26V31H25V30ZM26 30H27V31H26V30ZM27 30H28V31H27V30ZM28 30H28.5a0.5 0.5 0 0 1 0.5 0.5V31H28V30ZM31.5 30H31.5a0.5 0.5 0 0 1 0.5 0.5V31H31V30.5a0.5 0.5 0 0 1 0.5 -0.5ZM13 31H14V32H13V31ZM16 31H17V32H16V31ZM17 31H18V32H17V31ZM18 31H19V32H18V31ZM20.5 31H21V32H20.5a0.5 0.5 0 0 1 -0.5 -0.5V31.5a0.5 0.5 0 0 1 0.5 -0.5ZM21 31H22V32H21V31ZM22 31H22.5a0.5 0.5 0 0 1 0.5 0.5V32H22V31ZM28 31H29V32H28V31ZM29 31H29.5a0.5 0.5 0 0 1 0.5 0.5V31.5a0.5 0.5 0 0 1 -0.5 0.5H29V31ZM31 31H32V31.5a0.5 0.5 0 0 1 -0.5 0.5H31.5a0.5 0.5 0 0 1 -0.5 -0.5V31ZM13 32H14V32.5a0.5 0.5 0 0 1 -0.5 0.5H13.5a0.5 0.5 0 0 1 -0.5 -0.5V32ZM16 32H17V32.5a0.5 0.5 0 0 1 -0.5 0.5H16.5a0.5 0.5 0 0 1 -0.5 -0.5V32ZM18 32H19V32.5a0.5 0.5 0 0 1 -0.5 0.5H18.5a0.5 0.5 0 0 1 -0.5 -0.5V32ZM22 32H23V32.5a0.5 0.5 0 0 1 -0.5 0.5H22.5a0.5 0.5 0 0 1 -0.5 -0.5V32ZM28 32H29V32.5a0.5 0.5 0 0 1 -0.5 0.5H28.5a0.5 0.5 0 0 1 -0.5 -0.5V32ZM30.5 32H30.5a0.5 0.5 0 0 1 0.5 0.5V32.5a0.5 0.5 0 0 1 -0.5 0.5H30.5a0.5 0.5 0 0 1 -0.5 -0.5V32.5a0.5 0.5 0 0 1 0.5 -0.5Z\" fill=\"#1a1a1a\"/><path d=\"M6.2 4H8.8a2.2 2.2 0 0 1 2.2 2.2V8.8a2.2 2.2 0 0 1 -2.2 2.2H6.2a2.2 2.2 0 0 1 -2.2 -2.2V6.2a2.2 2.2 0 0 1 2.2 -2.2ZM6.4 5H8.6a1.4 1.4 0 0 1 1.4 1.4V8.6a1.4 1.4 0 0 1 -1.4 1.4H6.4a1.4 1.4 0 0 1 -1.4 -1.4V6.4a1.4 1.4 0 0 1 1.4 -1.4ZM28.2 4H30.8a2.2 2.2 0 0 1 2.2 2.2V8.8a2.2 2.2 0 0 1 -2.2 2.2H28.2a2.2 2.2 0 0 1 -2.2 -2.2V6.2a2.2 2.2 0 0 1 2.2 -2.2ZM28.4 5H30.6a1.4 1.4 0 0 1 1.4 1.4V8.6a1.4 1.4 0 0 1 -1.4 1.4H28.4a1.4 1.4 0 0 1 -1.4 -1.4V6.4a1.4 1.4 0 0 1 1.4 -1.4ZM6.2 26H8.8a2.2 2.2 0 0 1 2.2 2.2V30.8a2.2 2.2 0 0 1 -2.2 2.2H6.2a2.2 2.2 0 0 1 -2.2 -2.2V28.2a2.2 2.2 0 0 1 2.2 -2.2ZM6.4 27H8.6a1.4 1.4 0 0 1 1.4 1.4V30.6a1.4 1.4 0 0 1 -1.4 1.4H6.4a1.4 1.4 0 0 1 -1.4 -1.4V28.4a1.4 1.4 0 0 1 1.4 -1.4Z\" fill=\"#b25f00\" fill-rule=\"evenodd\"/><path d=\"M7 6H8a1 1 0 0 1 1 1V8a1 1 0 0 1 -1 1H7a1 1 0 0 1 -1 -1V7a1 1 0 0 1 1 -1ZM29 6H30a1 1 0 0 1 1 1V8a1 1 0 0 1 -1 1H29a1 1 0 0 1 -1 -1V7a1 1 0 0 1 1 -1ZM7 28H8a1 1 0 0 1 1 1V30a1 1 0 0 1 -1 1H7a1 1 0 0 1 -1 -1V29a1 1 0 0 1 1 -1Z\" fill=\"#b25f00\"/><path d=\"M16 14.4H21a1.6 1.6 0 0 1 1.6 1.6V21a1.6 1.6 0 0 1 -1.6 1.6H16a1.6 1.6 0 0 1 -1.6 -1.6V16a1.6 1.6 0 0 1 1.6 -1.6Z\" fill=\"#ffffff\"/><path d=\"M18.5 18.5L18.512 18.499L18.524 18.497L18.536 18.493L18.547 18.487L18.558 18.48L18.567 18.471L18.576 18.461L18.584 18.449L18.59 18.437L18.595 18.423L18.599 18.408L18.601 18.393L18.601 18.377L18.599 18.36L18.596 18.343L18.591 18.326L18.584 18.309L18.575 18.293L18.564 18.276L18.551 18.26L18.536 18.245L18.52 18.231L18.501 18.218L18.482 18.207L18.46 18.196L18.437 18.188L18.413 18.181L18.387 18.176L18.361 18.173L18.333 18.173L18.305 18.174L18.276 18.178L18.247 18.185L18.218 18.193L18.189 18.205L18.16 18.219L18.132 18.236L18.104 18.255L18.078 18.276L18.052 18.301L18.028 18.327L18.006 18.356L17.985 18.388L17.967 18.421L17.95 18.457L17.937 18.494L17.925 18.533L17.917 18.574L17.911 18.616L17.908 18.659L17.909 18.702L17.913 18.747L17.92 18.792L17.931 18.837L17.945 18.882L17.962 18.926L17.984 18.97L18.008 19.013L18.036 19.054L18.068 19.095L18.103 19.133L18.141 19.169L18.182 19.203L18.227 19.235L18.274 19.263L18.324 19.289L18.376 19.311L18.43 19.33L18.487 19.345L18.545 19.356L18.604 19.363L18.665 19.366L18.727 19.365L18.789 19.359L18.852 19.349L18.914 19.334L18.976 19.314L19.037 19.29L19.097 19.262L19.156 19.228L19.213 19.191L19.267 19.148L19.319 19.102L19.369 19.051L19.415 18.997L19.458 18.939L19.497 18.877L19.532 18.812L19.563 18.743L19.589 18.672L19.61 18.599L19.627 18.524L19.638 18.446L19.644 18.368L19.644 18.288L19.639 18.208L19.628 18.127L19.612 18.046L19.589 17.966L19.561 17.887L19.527 17.81L19.487 17.734L19.442 17.661L19.391 17.59L19.335 17.522L19.274 17.458L19.208 17.397L19.137 17.341L19.062 17.289L18.983 17.242L18.9 17.2L18.813 17.164L18.724 17.134L18.631 17.11L18.537 17.092L18.44 17.08L18.343 17.075L18.244 17.077L18.145 17.086L18.046 17.102L17.947 17.125L17.85 17.154L17.753 17.191L17.659 17.235L17.568 17.285L17.479 17.342L17.394 17.406L17.313 17.475L17.236 17.551L17.164 17.633L17.098 17.72L17.037 17.812L16.982 17.908L16.934 18.009L16.892 18.114L16.857 18.222L16.83 18.333L16.81 18.447L16.798 18.562L16.794 18.679L16.798 18.797L16.811 18.915L16.831 19.033L16.86 19.149L16.897 19.265L16.942 19.378L16.995 19.489L17.056 19.596L17.125 19.7L17.201 19.799L17.284 19.894L17.374 19.983L17.471 20.067L17.574 20.144L17.683 20.214L17.797 20.277L17.915 20.332L18.038 20.38L18.165 20.419L18.295 20.449L18.428 20.471L18.562 20.484L18.698 20.487L18.835 20.481L18.972 20.465L19.108 20.44L19.243 20.406L19.376 20.362L19.507 20.309L19.634 20.247L19.758 20.175L19.877 20.095L19.991 20.006L20.099 19.91L20.201 19.805L20.296 19.693L20.383 19.574L20.463 19.449L20.535 19.318L20.597 19.181L20.65 19.04L20.694 18.895L20.728 18.746L20.752 18.594L20.765 18.441L20.768 18.286L20.761 18.13L20.742 17.974L20.713 17.819L20.673 17.666L20.622 17.515L20.561 17.367L20.49 17.223L20.408 17.083L20.316 16.949L20.215 16.82L20.105 16.698L19.987 16.583L19.86 16.477L19.725 16.378L19.583 16.289L19.435 16.209L19.281 16.139L19.121 16.08L18.958 16.031L18.79 15.993L18.619 15.967L18.447 15.953L18.272 15.95L18.098 15.959L17.923 15.98L17.749 16.014L17.578 16.059L17.409 16.116L17.243 16.185L17.082 16.266L16.926 16.358L16.776 16.46L16.633 16.573L16.497 16.697L16.37 16.83L16.251 16.971L16.141 17.122L16.042 17.28L15.954 17.445L15.876 17.617L15.81 17.794L15.756 17.977L15.715 18.163L15.686 18.353L15.671 18.544L15.668 18.738L15.679 18.932L15.703 19.125L15.74 19.318L15.79 19.508L15.854 19.695L15.931 19.878L16.02 20.056L16.121 20.228\" fill=\"none\" stroke=\"#fc8f1b\" stroke-width=\"0.565\" stroke-linecap=\"round\" stroke-linejoin=\"round\"/></svg>"), format: "svg", width: 1.6cm)
      #v(2pt, weak: true)
      #text(size: 8pt, fill: gray)[chiph.re]]]]
    )
    #v(0.4em)
    // Identité et notes sur toute la largeur
    
    
    #v(0.3em)
    #line(length: 100%, stroke: 0.5pt + gray)
  ]
]

// Exercices (numéros sur carré ambre, sections soulignées en ambre)
#place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
#block(width: 100%, sticky: true, above: 3.5em, below: 1em)[
  #text(fill: rgb("#fc8f1b"), weight: "bold", size: 1.15em)[#smallcaps[Doubling, again and again]]
  #v(-0.6em)
  #line(length: 100%, stroke: 1.2pt + rgb("#fc8f1b"))
]

#block(width: 100%, inset: 0pt, sticky: true, below: 0.3em)[
  #grid(
    columns: (auto, 1fr, auto),
    column-gutter: 0.5em,
    align: horizon,
    box(fill: rgb("#e8590c"), radius: 3pt, inset: (x: 6pt, y: 3pt))[#text(fill: white, weight: "bold")[1]],
    [#text(weight: "bold")[Folding a sheet of paper to the Moon \[guided\]]],
    []
  )
]
#block(width: 100%, inset: 0pt, above: 0.5em)[
  #show math.equation.where(block: false): set text(top-edge: "bounds", bottom-edge: "bounds")
  #let ubu-colle() = { let m = query(selector(<ubu-coupure>).before(here())); if m.len() == 0 { return true }; let d = m.last(); let w = if page.flipped { page.height } else { page.width }; type(w) != length or d.location().position().x + 2 * d.value > w }
  #let ubu-calcul(it) = context { let m = query(selector(<ubu-coupure>).before(here())); let t = if m.len() == 0 { measure(it) } else { measure(width: m.last().value, it) }; let h = if page.flipped { page.width } else { page.height }; block(breakable: type(h) == length and t.height > 0.55 * h, it) }
  #let ubu-item(num, body, w: "a)", tete: none, avant: ()) = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; let d = 0.5em; let devant = []; for (m, l) in avant.rev() { let r = d + measure(m).width; devant = [#h(-r)#m#h(d)] + devant; d += measure(l).width + 0.5em }; let ligne(x) = [#h(-n)#devant#box(width: n - 0.5em, align(end, num))#h(0.5em)#x]; pad(left: n, if tete == none { ligne(body) } else { block(sticky: ubu-colle(), ligne(tete)); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }
  #let ubu-item-bloc(num, body, w: "a)") = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; pad(left: n, { block(sticky: true, above: 0pt, below: 0pt, place(top + left, dx: -n, box(width: n - 0.5em, align(end, num)))); v(0pt, weak: true); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }
  #let ubu-replie(ligne, cols) = { let c = ligne.clusters(); let n = c.position(x => x != " "); let retrait = calc.min(n + 2, calc.quo(cols, 2)); let bornes = (); let i = 0; let place = cols; let mini = n; while c.len() - i > place { let k = place; while k > mini and c.at(i + k) != " " and c.at(i + k - 1) != " " { k -= 1 }; if k <= mini { k = place }; let fin = i + k; while fin > i and c.at(fin - 1) == " " { fin -= 1 }; bornes.push((i, fin)); i += k; while i < c.len() and c.at(i) == " " { i += 1 }; place = cols - retrait - 2; mini = 0 }; if i < c.len() { bornes.push((i, c.len())) }; (retrait, bornes) }
  #let ubu-plages(corps) = if corps.has("text") { ((corps.text, x => x),) } else if corps.has("children") { corps.children.map(ubu-plages).sum(default: ()) } else if corps.has("child") { let (f, styles) = (corps.func(), corps.styles); ubu-plages(corps.child).map(((t, g)) => (t, x => f(g(x), styles))) } else { () }
  #let ubu-tranche(plages, a, b) = { let i = 0; for (t, g) in plages { let c = t.clusters(); let (d, f) = (calc.max(a - i, 0), calc.min(b - i, c.len())); if d < f { g(c.slice(d, f).join()) }; i += c.len() } }
  #let ubu-code(it) = { show raw.line: l => if l.text.trim() == "" or l.text.len() > 4000 { l } else { box(layout(t => { if t.width.pt().is-infinite() { l } else { let cols = calc.max(8, calc.floor(t.width / measure("0" * 100).width * 100 + 0.001)); if l.text.clusters().len() <= cols { l } else { let plages = ubu-plages(l.body); if plages.map(p => p.at(0)).join() != l.text or plages.map(p => p.at(0).clusters().len()).sum() != l.text.clusters().len() { plages = ((l.text, x => x),) }; let (retrait, bornes) = ubu-replie(l.text, cols); if bornes.len() > 30 { l } else { bornes.map(((a, b)) => ubu-tranche(plages, a, b)).join([#linebreak()#(" " * retrait)#text(fill: luma(110))[↪]#(" ")]) } } } })) }; it }
  // ubumark: fin de l’en-tête
  #block(sticky: true, above: 0pt, below: 0pt)
  #v(0pt, weak: true)
  #context block(width: 100%, sticky: ubu-colle())[
  Take a sheet of paper $0.1$ mm thick. Fold it in half, then in half again, and so on. *Imagine* that you can carry on for as long as you like. Let $u( n )$ be the thickness obtained after $n$ folds, in millimetres. So $u( 0 ) = 0.1$.
  ]
  
  #ubu-item(numbering("1)", 1), w: "1)", tete: [The first folds.])[#ubu-item(numbering("a)", 1), w: "a)")[Work out $u( 1 )$, $u( 2 )$ and $u( 3 )$.]
  #ubu-item(numbering("a)", 2), w: "a)")[What type of sequence is $u$? Give its common ratio, and say whether it is increasing or decreasing.]
  #ubu-item(numbering("a)", 3), w: "a)")[Express $u( n )$ in terms of $n$.]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 2), w: "1)", tete: [In your head.])[#ubu-item(numbering("a)", 1), w: "a)")[Work out $2^(10)$. Roughly by how much do ten folds multiply the thickness?]
  #ubu-item(numbering("a)", 2), w: "a)")[Without a calculator, give an order of magnitude for the thickness after $10$ folds, after $20$ folds, then after $30$ folds. Choose a suitable unit each time.]
  #ubu-item(numbering("a)", 3), w: "a)")[Work out $u( 20 )$ with a calculator, then convert it to metres. Was the order of magnitude right?]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 3), w: "1)", tete: [Higher and higher. Using a calculator or a spreadsheet, find the smallest number of folds for the thickness to exceed:])[#ubu-item(numbering("a)", 1), w: "a)")[the height of the Eiffel Tower, $330$ m, that is $330 thin 000$ mm;]
  #ubu-item(numbering("a)", 2), w: "a)")[the height of Mount Everest, $8 thin 849$ m;]
  #ubu-item(numbering("a)", 3), w: "a)")[the distance from the Earth to the Moon, $384 thin 400$ km, that is $3.844 times 10^(11)$ mm.]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 4), w: "1)", tete: [What about real life? An A4 sheet measures $21$ cm by $29.7$ cm. So its area is $623.7$ cm². Let $v( n )$ be the area of the sheet folded $n$ times, in cm². So $v( 0 ) = 623.7$.])[#ubu-item(numbering("a)", 1), w: "a)")[What type of sequence is $v$? Say whether it is increasing or decreasing, then express $v( n )$ in terms of $n$.]
  #ubu-item(numbering("a)", 2), w: "a)")[Work out the area and the thickness of the sheet folded $7$ times, then $10$ times.]
  #ubu-item(numbering("a)", 3), w: "a)")[Why can a real sheet not be folded as many times as you like?]]

]


#place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
#block(width: 100%, inset: 0pt, sticky: true, below: 0.3em)[
  #grid(
    columns: (auto, 1fr, auto),
    column-gutter: 0.5em,
    align: horizon,
    box(fill: rgb("#e8590c"), radius: 3pt, inset: (x: 6pt, y: 3pt))[#text(fill: white, weight: "bold")[2]],
    [#text(weight: "bold")[Folding a sheet of paper to the Moon \[autonomous\]]],
    []
  )
]
#block(width: 100%, inset: 0pt, above: 0.5em)[
  #show math.equation.where(block: false): set text(top-edge: "bounds", bottom-edge: "bounds")
  #let ubu-colle() = { let m = query(selector(<ubu-coupure>).before(here())); if m.len() == 0 { return true }; let d = m.last(); let w = if page.flipped { page.height } else { page.width }; type(w) != length or d.location().position().x + 2 * d.value > w }
  #let ubu-calcul(it) = context { let m = query(selector(<ubu-coupure>).before(here())); let t = if m.len() == 0 { measure(it) } else { measure(width: m.last().value, it) }; let h = if page.flipped { page.width } else { page.height }; block(breakable: type(h) == length and t.height > 0.55 * h, it) }
  #let ubu-item(num, body, w: "a)", tete: none, avant: ()) = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; let d = 0.5em; let devant = []; for (m, l) in avant.rev() { let r = d + measure(m).width; devant = [#h(-r)#m#h(d)] + devant; d += measure(l).width + 0.5em }; let ligne(x) = [#h(-n)#devant#box(width: n - 0.5em, align(end, num))#h(0.5em)#x]; pad(left: n, if tete == none { ligne(body) } else { block(sticky: ubu-colle(), ligne(tete)); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }
  #let ubu-item-bloc(num, body, w: "a)") = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; pad(left: n, { block(sticky: true, above: 0pt, below: 0pt, place(top + left, dx: -n, box(width: n - 0.5em, align(end, num)))); v(0pt, weak: true); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }
  #let ubu-replie(ligne, cols) = { let c = ligne.clusters(); let n = c.position(x => x != " "); let retrait = calc.min(n + 2, calc.quo(cols, 2)); let bornes = (); let i = 0; let place = cols; let mini = n; while c.len() - i > place { let k = place; while k > mini and c.at(i + k) != " " and c.at(i + k - 1) != " " { k -= 1 }; if k <= mini { k = place }; let fin = i + k; while fin > i and c.at(fin - 1) == " " { fin -= 1 }; bornes.push((i, fin)); i += k; while i < c.len() and c.at(i) == " " { i += 1 }; place = cols - retrait - 2; mini = 0 }; if i < c.len() { bornes.push((i, c.len())) }; (retrait, bornes) }
  #let ubu-plages(corps) = if corps.has("text") { ((corps.text, x => x),) } else if corps.has("children") { corps.children.map(ubu-plages).sum(default: ()) } else if corps.has("child") { let (f, styles) = (corps.func(), corps.styles); ubu-plages(corps.child).map(((t, g)) => (t, x => f(g(x), styles))) } else { () }
  #let ubu-tranche(plages, a, b) = { let i = 0; for (t, g) in plages { let c = t.clusters(); let (d, f) = (calc.max(a - i, 0), calc.min(b - i, c.len())); if d < f { g(c.slice(d, f).join()) }; i += c.len() } }
  #let ubu-code(it) = { show raw.line: l => if l.text.trim() == "" or l.text.len() > 4000 { l } else { box(layout(t => { if t.width.pt().is-infinite() { l } else { let cols = calc.max(8, calc.floor(t.width / measure("0" * 100).width * 100 + 0.001)); if l.text.clusters().len() <= cols { l } else { let plages = ubu-plages(l.body); if plages.map(p => p.at(0)).join() != l.text or plages.map(p => p.at(0).clusters().len()).sum() != l.text.clusters().len() { plages = ((l.text, x => x),) }; let (retrait, bornes) = ubu-replie(l.text, cols); if bornes.len() > 30 { l } else { bornes.map(((a, b)) => ubu-tranche(plages, a, b)).join([#linebreak()#(" " * retrait)#text(fill: luma(110))[↪]#(" ")]) } } } })) }; it }
  // ubumark: fin de l’en-tête
  #block(sticky: true, above: 0pt, below: 0pt)
  #v(0pt, weak: true)
  #context block(width: 100%, sticky: ubu-colle())[
  Take a sheet of paper $0.1$ mm thick. Fold it in half, then in half again, and so on. *Imagine* that you can carry on for as long as you like. Let $u( n )$ be the thickness obtained after $n$ folds, in millimetres.
  ]
  
  #ubu-item(numbering("1)", 1), w: "1)")[What type of sequence is $u$? Express $u( n )$ in terms of $n$.]
  #ubu-item(numbering("1)", 2), w: "1)")[Without a calculator, give an order of magnitude for the thickness after $10$ folds, then after $20$ folds. You may start by working out $2^(10)$.]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 3), w: "1)", tete: [Using a calculator or a spreadsheet, find the smallest number of folds for the thickness to exceed:])[#ubu-item(numbering("a)", 1), w: "a)")[the height of Mount Everest, $8 thin 849$ m;]
  #ubu-item(numbering("a)", 2), w: "a)")[the distance from the Earth to the Moon, $384 thin 400$ km. Remember that $1$ km is equal to $10^6$ mm.]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 4), w: "1)", tete: [What about real life? An A4 sheet measures $21$ cm by $29.7$ cm. Let $v( n )$ be the area of the sheet folded $n$ times, in cm².])[#ubu-item(numbering("a)", 1), w: "a)")[Express $v( n )$ in terms of $n$.]
  #ubu-item(numbering("a)", 2), w: "a)")[Work out the area and the thickness of the sheet folded $10$ times. What can you conclude?]]

]


#place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
#block(width: 100%, inset: 0pt, sticky: true, below: 0.3em)[
  #grid(
    columns: (auto, 1fr, auto),
    column-gutter: 0.5em,
    align: horizon,
    box(fill: rgb("#e8590c"), radius: 3pt, inset: (x: 6pt, y: 3pt))[#text(fill: white, weight: "bold")[3]],
    [#text(weight: "bold")[The water lily that doubles every day \[guided\]]],
    []
  )
]
#block(width: 100%, inset: 0pt, above: 0.5em)[
  #show math.equation.where(block: false): set text(top-edge: "bounds", bottom-edge: "bounds")
  #let ubu-colle() = { let m = query(selector(<ubu-coupure>).before(here())); if m.len() == 0 { return true }; let d = m.last(); let w = if page.flipped { page.height } else { page.width }; type(w) != length or d.location().position().x + 2 * d.value > w }
  #let ubu-calcul(it) = context { let m = query(selector(<ubu-coupure>).before(here())); let t = if m.len() == 0 { measure(it) } else { measure(width: m.last().value, it) }; let h = if page.flipped { page.width } else { page.height }; block(breakable: type(h) == length and t.height > 0.55 * h, it) }
  #let ubu-item(num, body, w: "a)", tete: none, avant: ()) = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; let d = 0.5em; let devant = []; for (m, l) in avant.rev() { let r = d + measure(m).width; devant = [#h(-r)#m#h(d)] + devant; d += measure(l).width + 0.5em }; let ligne(x) = [#h(-n)#devant#box(width: n - 0.5em, align(end, num))#h(0.5em)#x]; pad(left: n, if tete == none { ligne(body) } else { block(sticky: ubu-colle(), ligne(tete)); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }
  #let ubu-item-bloc(num, body, w: "a)") = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; pad(left: n, { block(sticky: true, above: 0pt, below: 0pt, place(top + left, dx: -n, box(width: n - 0.5em, align(end, num)))); v(0pt, weak: true); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }
  #let ubu-replie(ligne, cols) = { let c = ligne.clusters(); let n = c.position(x => x != " "); let retrait = calc.min(n + 2, calc.quo(cols, 2)); let bornes = (); let i = 0; let place = cols; let mini = n; while c.len() - i > place { let k = place; while k > mini and c.at(i + k) != " " and c.at(i + k - 1) != " " { k -= 1 }; if k <= mini { k = place }; let fin = i + k; while fin > i and c.at(fin - 1) == " " { fin -= 1 }; bornes.push((i, fin)); i += k; while i < c.len() and c.at(i) == " " { i += 1 }; place = cols - retrait - 2; mini = 0 }; if i < c.len() { bornes.push((i, c.len())) }; (retrait, bornes) }
  #let ubu-plages(corps) = if corps.has("text") { ((corps.text, x => x),) } else if corps.has("children") { corps.children.map(ubu-plages).sum(default: ()) } else if corps.has("child") { let (f, styles) = (corps.func(), corps.styles); ubu-plages(corps.child).map(((t, g)) => (t, x => f(g(x), styles))) } else { () }
  #let ubu-tranche(plages, a, b) = { let i = 0; for (t, g) in plages { let c = t.clusters(); let (d, f) = (calc.max(a - i, 0), calc.min(b - i, c.len())); if d < f { g(c.slice(d, f).join()) }; i += c.len() } }
  #let ubu-code(it) = { show raw.line: l => if l.text.trim() == "" or l.text.len() > 4000 { l } else { box(layout(t => { if t.width.pt().is-infinite() { l } else { let cols = calc.max(8, calc.floor(t.width / measure("0" * 100).width * 100 + 0.001)); if l.text.clusters().len() <= cols { l } else { let plages = ubu-plages(l.body); if plages.map(p => p.at(0)).join() != l.text or plages.map(p => p.at(0).clusters().len()).sum() != l.text.clusters().len() { plages = ((l.text, x => x),) }; let (retrait, bornes) = ubu-replie(l.text, cols); if bornes.len() > 30 { l } else { bornes.map(((a, b)) => ubu-tranche(plages, a, b)).join([#linebreak()#(" " * retrait)#text(fill: luma(110))[↪]#(" ")]) } } } })) }; it }
  // ubumark: fin de l’en-tête
  #block(sticky: true, above: 0pt, below: 0pt)
  #v(0pt, weak: true)
  #context block(width: 100%, sticky: ubu-colle())[
  Here is a well-known riddle. A water lily grows on a lake. Every day, its area doubles. At the end of the 30th day, it covers the whole lake.
  ]
  
  #ubu-item(numbering("1)", 1), w: "1)", tete: [The riddle.])[#ubu-item(numbering("a)", 1), w: "a)")[At the end of which day does the water lily cover half of the lake?]
  #ubu-item(numbering("a)", 2), w: "a)")[At the end of which day does it cover a quarter of the lake?]
  #ubu-item(numbering("a)", 3), w: "a)")[Another water lily starts from almost nothing and grows by the *same area* every day. It also covers the whole lake in $30$ days. On which day does it cover half of the lake? What mistake might someone make in question a)?]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 2), w: "1)", tete: [Going back in time. Let $v( k )$ be the fraction of the lake covered $k$ days *before* the end of the 30th day. So $v( 0 ) = 1$.])[#ubu-item(numbering("a)", 1), w: "a)")[What type of sequence is $v$? Express $v( k )$ in terms of $k$.]
  #ubu-item(numbering("a)", 2), w: "a)")[What fraction of the lake is covered at the end of the 25th day? Give a fraction, then a percentage to one decimal place.]
  #ubu-item(numbering("a)", 3), w: "a)")[With a calculator, find the smallest whole number $k$ such that $v( k )$ is less than $1$ %. Which day is this? Interpret the result.]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 3), w: "1)", tete: [Changing the start or the lake.])[#ubu-item(numbering("a)", 1), w: "a)")[At the start, there are *two* water lilies identical to the first one. At the end of which day is the lake covered?]
  #ubu-item(numbering("a)", 2), w: "a)")[There is only one water lily again, but the lake is twice as large. At the end of which day is the lake covered?]
  #ubu-item(numbering("a)", 3), w: "a)")[What if the lake is $1 thin 000$ times as large?]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 4), w: "1)", tete: [Taking action. We go back to the first lake, with a single water lily.])[#ubu-item(numbering("a)", 1), w: "a)")[At the end of the 28th day, three quarters of the water lily is pulled out. The rest keeps doubling every day. At the end of which day is the lake covered? How many days have been gained?]
  #ubu-item(numbering("a)", 2), w: "a)")[We try something else: every evening, after the doubling, $40$ % of the area is pulled out. By how much is the area multiplied from one evening to the next? What happens to the water lily?]
  #ubu-item(numbering("a)", 3), w: "a)")[Same question if $60$ % is pulled out every evening. What percentage must be pulled out for the area to stay the same?]]

]


#place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
#block(width: 100%, inset: 0pt, sticky: true, below: 0.3em)[
  #grid(
    columns: (auto, 1fr, auto),
    column-gutter: 0.5em,
    align: horizon,
    box(fill: rgb("#e8590c"), radius: 3pt, inset: (x: 6pt, y: 3pt))[#text(fill: white, weight: "bold")[4]],
    [#text(weight: "bold")[The water lily that doubles every day \[autonomous\]]],
    []
  )
]
#block(width: 100%, inset: 0pt, above: 0.5em)[
  #show math.equation.where(block: false): set text(top-edge: "bounds", bottom-edge: "bounds")
  #let ubu-colle() = { let m = query(selector(<ubu-coupure>).before(here())); if m.len() == 0 { return true }; let d = m.last(); let w = if page.flipped { page.height } else { page.width }; type(w) != length or d.location().position().x + 2 * d.value > w }
  #let ubu-calcul(it) = context { let m = query(selector(<ubu-coupure>).before(here())); let t = if m.len() == 0 { measure(it) } else { measure(width: m.last().value, it) }; let h = if page.flipped { page.width } else { page.height }; block(breakable: type(h) == length and t.height > 0.55 * h, it) }
  #let ubu-item(num, body, w: "a)", tete: none, avant: ()) = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; let d = 0.5em; let devant = []; for (m, l) in avant.rev() { let r = d + measure(m).width; devant = [#h(-r)#m#h(d)] + devant; d += measure(l).width + 0.5em }; let ligne(x) = [#h(-n)#devant#box(width: n - 0.5em, align(end, num))#h(0.5em)#x]; pad(left: n, if tete == none { ligne(body) } else { block(sticky: ubu-colle(), ligne(tete)); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }
  #let ubu-item-bloc(num, body, w: "a)") = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; pad(left: n, { block(sticky: true, above: 0pt, below: 0pt, place(top + left, dx: -n, box(width: n - 0.5em, align(end, num)))); v(0pt, weak: true); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }
  #let ubu-replie(ligne, cols) = { let c = ligne.clusters(); let n = c.position(x => x != " "); let retrait = calc.min(n + 2, calc.quo(cols, 2)); let bornes = (); let i = 0; let place = cols; let mini = n; while c.len() - i > place { let k = place; while k > mini and c.at(i + k) != " " and c.at(i + k - 1) != " " { k -= 1 }; if k <= mini { k = place }; let fin = i + k; while fin > i and c.at(fin - 1) == " " { fin -= 1 }; bornes.push((i, fin)); i += k; while i < c.len() and c.at(i) == " " { i += 1 }; place = cols - retrait - 2; mini = 0 }; if i < c.len() { bornes.push((i, c.len())) }; (retrait, bornes) }
  #let ubu-plages(corps) = if corps.has("text") { ((corps.text, x => x),) } else if corps.has("children") { corps.children.map(ubu-plages).sum(default: ()) } else if corps.has("child") { let (f, styles) = (corps.func(), corps.styles); ubu-plages(corps.child).map(((t, g)) => (t, x => f(g(x), styles))) } else { () }
  #let ubu-tranche(plages, a, b) = { let i = 0; for (t, g) in plages { let c = t.clusters(); let (d, f) = (calc.max(a - i, 0), calc.min(b - i, c.len())); if d < f { g(c.slice(d, f).join()) }; i += c.len() } }
  #let ubu-code(it) = { show raw.line: l => if l.text.trim() == "" or l.text.len() > 4000 { l } else { box(layout(t => { if t.width.pt().is-infinite() { l } else { let cols = calc.max(8, calc.floor(t.width / measure("0" * 100).width * 100 + 0.001)); if l.text.clusters().len() <= cols { l } else { let plages = ubu-plages(l.body); if plages.map(p => p.at(0)).join() != l.text or plages.map(p => p.at(0).clusters().len()).sum() != l.text.clusters().len() { plages = ((l.text, x => x),) }; let (retrait, bornes) = ubu-replie(l.text, cols); if bornes.len() > 30 { l } else { bornes.map(((a, b)) => ubu-tranche(plages, a, b)).join([#linebreak()#(" " * retrait)#text(fill: luma(110))[↪]#(" ")]) } } } })) }; it }
  // ubumark: fin de l’en-tête
  #block(sticky: true, above: 0pt, below: 0pt)
  #v(0pt, weak: true)
  #context block(width: 100%, sticky: ubu-colle())[
  Here is a well-known riddle. A water lily grows on a lake. Every day, its area doubles. At the end of the 30th day, it covers the whole lake.
  ]
  
  #ubu-item(numbering("1)", 1), w: "1)")[At the end of which day does the water lily cover half of the lake? Explain.]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 2), w: "1)", tete: [Let $v( k )$ be the fraction of the lake covered $k$ days *before* the end of the 30th day. So $v( 0 ) = 1$.])[#ubu-item(numbering("a)", 1), w: "a)")[What type of sequence is $v$? Express $v( k )$ in terms of $k$.]
  #ubu-item(numbering("a)", 2), w: "a)")[We look at the lake at the end of each day. On which day does the water lily cover more than $1$ % of the lake for the first time? Interpret the result.]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 3), w: "1)", tete: [At the end of which day is the lake covered:])[#ubu-item(numbering("a)", 1), w: "a)")[if there are two water lilies identical to the first one at the start?]
  #ubu-item(numbering("a)", 2), w: "a)")[if there is only one water lily, but the lake is $1 thin 000$ times as large?]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 4), w: "1)", tete: [To slow the water lily down, part of its area is pulled out every evening, after the doubling.])[#ubu-item(numbering("a)", 1), w: "a)")[Every evening, $40$ % of the area is pulled out. What happens to the water lily?]
  #ubu-item(numbering("a)", 2), w: "a)")[Same question with $60$ %.]
  #ubu-item(numbering("a)", 3), w: "a)")[What percentage must be pulled out for the area to stay the same?]]

]


#place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
#block(width: 100%, inset: 0pt, sticky: true, below: 0.3em)[
  #grid(
    columns: (auto, 1fr, auto),
    column-gutter: 0.5em,
    align: horizon,
    box(fill: rgb("#e8590c"), radius: 3pt, inset: (x: 6pt, y: 3pt))[#text(fill: white, weight: "bold")[5]],
    [#text(weight: "bold")[How many ancestors a thousand years ago? \[guided\]]],
    []
  )
]
#block(width: 100%, inset: 0pt, above: 0.5em)[
  #show math.equation.where(block: false): set text(top-edge: "bounds", bottom-edge: "bounds")
  #let ubu-colle() = { let m = query(selector(<ubu-coupure>).before(here())); if m.len() == 0 { return true }; let d = m.last(); let w = if page.flipped { page.height } else { page.width }; type(w) != length or d.location().position().x + 2 * d.value > w }
  #let ubu-calcul(it) = context { let m = query(selector(<ubu-coupure>).before(here())); let t = if m.len() == 0 { measure(it) } else { measure(width: m.last().value, it) }; let h = if page.flipped { page.width } else { page.height }; block(breakable: type(h) == length and t.height > 0.55 * h, it) }
  #let ubu-item(num, body, w: "a)", tete: none, avant: ()) = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; let d = 0.5em; let devant = []; for (m, l) in avant.rev() { let r = d + measure(m).width; devant = [#h(-r)#m#h(d)] + devant; d += measure(l).width + 0.5em }; let ligne(x) = [#h(-n)#devant#box(width: n - 0.5em, align(end, num))#h(0.5em)#x]; pad(left: n, if tete == none { ligne(body) } else { block(sticky: ubu-colle(), ligne(tete)); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }
  #let ubu-item-bloc(num, body, w: "a)") = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; pad(left: n, { block(sticky: true, above: 0pt, below: 0pt, place(top + left, dx: -n, box(width: n - 0.5em, align(end, num)))); v(0pt, weak: true); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }
  #let ubu-replie(ligne, cols) = { let c = ligne.clusters(); let n = c.position(x => x != " "); let retrait = calc.min(n + 2, calc.quo(cols, 2)); let bornes = (); let i = 0; let place = cols; let mini = n; while c.len() - i > place { let k = place; while k > mini and c.at(i + k) != " " and c.at(i + k - 1) != " " { k -= 1 }; if k <= mini { k = place }; let fin = i + k; while fin > i and c.at(fin - 1) == " " { fin -= 1 }; bornes.push((i, fin)); i += k; while i < c.len() and c.at(i) == " " { i += 1 }; place = cols - retrait - 2; mini = 0 }; if i < c.len() { bornes.push((i, c.len())) }; (retrait, bornes) }
  #let ubu-plages(corps) = if corps.has("text") { ((corps.text, x => x),) } else if corps.has("children") { corps.children.map(ubu-plages).sum(default: ()) } else if corps.has("child") { let (f, styles) = (corps.func(), corps.styles); ubu-plages(corps.child).map(((t, g)) => (t, x => f(g(x), styles))) } else { () }
  #let ubu-tranche(plages, a, b) = { let i = 0; for (t, g) in plages { let c = t.clusters(); let (d, f) = (calc.max(a - i, 0), calc.min(b - i, c.len())); if d < f { g(c.slice(d, f).join()) }; i += c.len() } }
  #let ubu-code(it) = { show raw.line: l => if l.text.trim() == "" or l.text.len() > 4000 { l } else { box(layout(t => { if t.width.pt().is-infinite() { l } else { let cols = calc.max(8, calc.floor(t.width / measure("0" * 100).width * 100 + 0.001)); if l.text.clusters().len() <= cols { l } else { let plages = ubu-plages(l.body); if plages.map(p => p.at(0)).join() != l.text or plages.map(p => p.at(0).clusters().len()).sum() != l.text.clusters().len() { plages = ((l.text, x => x),) }; let (retrait, bornes) = ubu-replie(l.text, cols); if bornes.len() > 30 { l } else { bornes.map(((a, b)) => ubu-tranche(plages, a, b)).join([#linebreak()#(" " * retrait)#text(fill: luma(110))[↪]#(" ")]) } } } })) }; it }
  // ubumark: fin de l’en-tête
  #block(sticky: true, above: 0pt, below: 0pt)
  #v(0pt, weak: true)
  #context block(width: 100%, sticky: ubu-colle())[
  Every person has $2$ biological parents. Each of them also has $2$ biological parents, and so on. Let $u( n )$ be the number of ancestors of a person in the $n$th generation before them: their parents are generation $1$, their grandparents are generation $2$. So $u( 1 ) = 2$. We count $25$ years per generation.
  ]
  
  #ubu-item(numbering("1)", 1), w: "1)", tete: [The family tree.])[#ubu-item(numbering("a)", 1), w: "a)")[Work out $u( 2 )$, $u( 3 )$ and $u( 4 )$.]
  #ubu-item(numbering("a)", 2), w: "a)")[What type of sequence is $u$? Show that $u(n)=2^n$.]
  #ubu-item(numbering("a)", 3), w: "a)")[Work out $u( 10 )$. Roughly how many years ago did these ancestors live?]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 2), w: "1)", tete: [A thousand years ago.])[#ubu-item(numbering("a)", 1), w: "a)")[How many generations are there in $1 thin 000$ years?]
  #ubu-item(numbering("a)", 2), w: "a)")[Without a calculator, give an order of magnitude for the number of ancestors in this generation. You may use $2^(10) approx 10^3$.]
  #ubu-item(numbering("a)", 3), w: "a)")[A thousand years ago, there were about $300$ million people on Earth (this is an estimate). Compare. What do you think of this?]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 3), w: "1)", tete: [Where does it go wrong?])[#ubu-item(numbering("a)", 1), w: "a)")[With a calculator, find the first generation for which $u( n )$ exceeds $300$ million.]
  #ubu-item(numbering("a)", 2), w: "a)")[How many years before us is this?]
  #ubu-item(numbering("a)", 3), w: "a)")[We now count $30$ years per generation. How many complete generations are there in $1 thin 000$ years? Does the problem disappear?]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 4), w: "1)", tete: [The explanation. In the figure, the person's parents are first cousins: they have two grandparents in common, the couple in orange.])[#import "@preview/cetz:0.3.0"
  
  #align(center)[
  #cetz.canvas({
    import cetz.draw: *
    scale(x: 0.5205, y: 0.5205)
    rect((-9, -0.6), (5.6, 5.4), stroke: none)
    content((-9, 5.4), anchor: "north-west", box(width: 7.599cm, height: 3.123cm, clip: true, place(top + left, dx: -1cm, dy: -1cm, cetz.canvas({
      import cetz.draw: *
      scale(x: 0.5205, y: 0.5205)
      rect((-10.921, -2.521), (7.521, 7.321), stroke: none)
      // element seg_3
      line((0, 0), (-2.7, 1.6), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_6
      line((0, 0), (2.7, 1.6), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_9
      line((-2.7, 1.6), (-4, 3.2), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_12
      line((-2.7, 1.6), (-1.4, 3.2), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_15
      line((2.7, 1.6), (1.4, 3.2), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_18
      line((2.7, 1.6), (4, 3.2), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_21
      line((-4, 3.2), (-5, 4.8), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_24
      line((-4, 3.2), (-3, 4.8), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_27
      line((-1.4, 3.2), (-1, 4.8), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_30
      line((-1.4, 3.2), (1, 4.8), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_33
      line((1.4, 3.2), (-1, 4.8), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_36
      line((1.4, 3.2), (1, 4.8), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_39
      line((4, 3.2), (3, 4.8), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_42
      line((4, 3.2), (5, 4.8), stroke: rgb("#6c727e") + 1.5pt)
      // element pt_43
      circle((0, 0), radius: 0.154, fill: rgb("#2563eb"), stroke: none)
      // element pt_44
      circle((-2.7, 1.6), radius: 0.154, fill: rgb("#2563eb"), stroke: none)
      // element pt_45
      circle((2.7, 1.6), radius: 0.154, fill: rgb("#2563eb"), stroke: none)
      // element pt_46
      circle((-4, 3.2), radius: 0.154, fill: rgb("#2563eb"), stroke: none)
      // element pt_47
      circle((-1.4, 3.2), radius: 0.154, fill: rgb("#2563eb"), stroke: none)
      // element pt_48
      circle((1.4, 3.2), radius: 0.154, fill: rgb("#2563eb"), stroke: none)
      // element pt_49
      circle((4, 3.2), radius: 0.154, fill: rgb("#2563eb"), stroke: none)
      // element pt_50
      circle((-5, 4.8), radius: 0.154, fill: rgb("#2563eb"), stroke: none)
      // element pt_51
      circle((-3, 4.8), radius: 0.154, fill: rgb("#2563eb"), stroke: none)
      // element pt_52
      circle((-1, 4.8), radius: 0.154, fill: rgb("#b65a00"), stroke: none)
      // element pt_53
      circle((1, 4.8), radius: 0.154, fill: rgb("#b65a00"), stroke: none)
      // element pt_54
      circle((3, 4.8), radius: 0.154, fill: rgb("#2563eb"), stroke: none)
      // element pt_55
      circle((5, 4.8), radius: 0.154, fill: rgb("#2563eb"), stroke: none)
      // element txt_56
      // element txt_57
      // element txt_58
      // element txt_59
    }))))
    content((-7.4, 0), text(size: 9pt, fill: rgb("#000000"), "the person"))
    content((-7.4, 1.6), text(size: 9pt, fill: rgb("#000000"), "generation 1"))
    content((-7.4, 3.2), text(size: 9pt, fill: rgb("#000000"), "generation 2"))
    content((-7.4, 4.8), text(size: 9pt, fill: rgb("#000000"), "generation 3"))
  })
  ]
  
  #ubu-item(numbering("a)", 1), w: "a)")[On the figure, count the parents, the grandparents and the great-grandparents of this person. Compare with $u( 1 )$, $u( 2 )$ and $u( 3 )$.]
  #ubu-item(numbering("a)", 2), w: "a)")[In generation $4$, how many different ancestors does this person have, if nobody else appears twice? Compare with $u( 4 )$.]
  #ubu-item(numbering("a)", 3), w: "a)")[What does $u( n )$ really count? Explain the result of question 2).]]

]


#place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
#block(width: 100%, inset: 0pt, sticky: true, below: 0.3em)[
  #grid(
    columns: (auto, 1fr, auto),
    column-gutter: 0.5em,
    align: horizon,
    box(fill: rgb("#e8590c"), radius: 3pt, inset: (x: 6pt, y: 3pt))[#text(fill: white, weight: "bold")[6]],
    [#text(weight: "bold")[How many ancestors a thousand years ago? \[autonomous\]]],
    []
  )
]
#block(width: 100%, inset: 0pt, above: 0.5em)[
  #show math.equation.where(block: false): set text(top-edge: "bounds", bottom-edge: "bounds")
  #let ubu-colle() = { let m = query(selector(<ubu-coupure>).before(here())); if m.len() == 0 { return true }; let d = m.last(); let w = if page.flipped { page.height } else { page.width }; type(w) != length or d.location().position().x + 2 * d.value > w }
  #let ubu-calcul(it) = context { let m = query(selector(<ubu-coupure>).before(here())); let t = if m.len() == 0 { measure(it) } else { measure(width: m.last().value, it) }; let h = if page.flipped { page.width } else { page.height }; block(breakable: type(h) == length and t.height > 0.55 * h, it) }
  #let ubu-item(num, body, w: "a)", tete: none, avant: ()) = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; let d = 0.5em; let devant = []; for (m, l) in avant.rev() { let r = d + measure(m).width; devant = [#h(-r)#m#h(d)] + devant; d += measure(l).width + 0.5em }; let ligne(x) = [#h(-n)#devant#box(width: n - 0.5em, align(end, num))#h(0.5em)#x]; pad(left: n, if tete == none { ligne(body) } else { block(sticky: ubu-colle(), ligne(tete)); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }
  #let ubu-item-bloc(num, body, w: "a)") = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; pad(left: n, { block(sticky: true, above: 0pt, below: 0pt, place(top + left, dx: -n, box(width: n - 0.5em, align(end, num)))); v(0pt, weak: true); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }
  #let ubu-replie(ligne, cols) = { let c = ligne.clusters(); let n = c.position(x => x != " "); let retrait = calc.min(n + 2, calc.quo(cols, 2)); let bornes = (); let i = 0; let place = cols; let mini = n; while c.len() - i > place { let k = place; while k > mini and c.at(i + k) != " " and c.at(i + k - 1) != " " { k -= 1 }; if k <= mini { k = place }; let fin = i + k; while fin > i and c.at(fin - 1) == " " { fin -= 1 }; bornes.push((i, fin)); i += k; while i < c.len() and c.at(i) == " " { i += 1 }; place = cols - retrait - 2; mini = 0 }; if i < c.len() { bornes.push((i, c.len())) }; (retrait, bornes) }
  #let ubu-plages(corps) = if corps.has("text") { ((corps.text, x => x),) } else if corps.has("children") { corps.children.map(ubu-plages).sum(default: ()) } else if corps.has("child") { let (f, styles) = (corps.func(), corps.styles); ubu-plages(corps.child).map(((t, g)) => (t, x => f(g(x), styles))) } else { () }
  #let ubu-tranche(plages, a, b) = { let i = 0; for (t, g) in plages { let c = t.clusters(); let (d, f) = (calc.max(a - i, 0), calc.min(b - i, c.len())); if d < f { g(c.slice(d, f).join()) }; i += c.len() } }
  #let ubu-code(it) = { show raw.line: l => if l.text.trim() == "" or l.text.len() > 4000 { l } else { box(layout(t => { if t.width.pt().is-infinite() { l } else { let cols = calc.max(8, calc.floor(t.width / measure("0" * 100).width * 100 + 0.001)); if l.text.clusters().len() <= cols { l } else { let plages = ubu-plages(l.body); if plages.map(p => p.at(0)).join() != l.text or plages.map(p => p.at(0).clusters().len()).sum() != l.text.clusters().len() { plages = ((l.text, x => x),) }; let (retrait, bornes) = ubu-replie(l.text, cols); if bornes.len() > 30 { l } else { bornes.map(((a, b)) => ubu-tranche(plages, a, b)).join([#linebreak()#(" " * retrait)#text(fill: luma(110))[↪]#(" ")]) } } } })) }; it }
  // ubumark: fin de l’en-tête
  #block(sticky: true, above: 0pt, below: 0pt)
  #v(0pt, weak: true)
  #context block(width: 100%, sticky: ubu-colle())[
  Every person has $2$ biological parents. Each of them also has $2$ biological parents, and so on. Let $u( n )$ be the number of ancestors of a person in the $n$th generation before them: their parents are generation $1$, their grandparents are generation $2$. We count $25$ years per generation.
  ]
  
  #ubu-item(numbering("1)", 1), w: "1)")[What type of sequence is $u$? Express $u( n )$ in terms of $n$.]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 2), w: "1)", tete: [A thousand years ago, there were about $300$ million people on Earth (this is an estimate).])[#ubu-item(numbering("a)", 1), w: "a)")[According to the formula, how many ancestors did a person have $1 thin 000$ years ago? Compare with the population of the Earth.]
  #ubu-item(numbering("a)", 2), w: "a)")[With a calculator, find the first generation for which $u( n )$ exceeds $300$ million. How many years before us is this?]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 3), w: "1)", tete: [In the figure, the person's parents are first cousins: they have two grandparents in common, the couple in orange.])[#import "@preview/cetz:0.3.0"
  
  #align(center)[
  #cetz.canvas({
    import cetz.draw: *
    scale(x: 0.5205, y: 0.5205)
    rect((-9, -0.6), (5.6, 5.4), stroke: none)
    content((-9, 5.4), anchor: "north-west", box(width: 7.599cm, height: 3.123cm, clip: true, place(top + left, dx: -1cm, dy: -1cm, cetz.canvas({
      import cetz.draw: *
      scale(x: 0.5205, y: 0.5205)
      rect((-10.921, -2.521), (7.521, 7.321), stroke: none)
      // element seg_3
      line((0, 0), (-2.7, 1.6), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_6
      line((0, 0), (2.7, 1.6), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_9
      line((-2.7, 1.6), (-4, 3.2), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_12
      line((-2.7, 1.6), (-1.4, 3.2), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_15
      line((2.7, 1.6), (1.4, 3.2), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_18
      line((2.7, 1.6), (4, 3.2), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_21
      line((-4, 3.2), (-5, 4.8), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_24
      line((-4, 3.2), (-3, 4.8), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_27
      line((-1.4, 3.2), (-1, 4.8), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_30
      line((-1.4, 3.2), (1, 4.8), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_33
      line((1.4, 3.2), (-1, 4.8), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_36
      line((1.4, 3.2), (1, 4.8), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_39
      line((4, 3.2), (3, 4.8), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_42
      line((4, 3.2), (5, 4.8), stroke: rgb("#6c727e") + 1.5pt)
      // element pt_43
      circle((0, 0), radius: 0.154, fill: rgb("#2563eb"), stroke: none)
      // element pt_44
      circle((-2.7, 1.6), radius: 0.154, fill: rgb("#2563eb"), stroke: none)
      // element pt_45
      circle((2.7, 1.6), radius: 0.154, fill: rgb("#2563eb"), stroke: none)
      // element pt_46
      circle((-4, 3.2), radius: 0.154, fill: rgb("#2563eb"), stroke: none)
      // element pt_47
      circle((-1.4, 3.2), radius: 0.154, fill: rgb("#2563eb"), stroke: none)
      // element pt_48
      circle((1.4, 3.2), radius: 0.154, fill: rgb("#2563eb"), stroke: none)
      // element pt_49
      circle((4, 3.2), radius: 0.154, fill: rgb("#2563eb"), stroke: none)
      // element pt_50
      circle((-5, 4.8), radius: 0.154, fill: rgb("#2563eb"), stroke: none)
      // element pt_51
      circle((-3, 4.8), radius: 0.154, fill: rgb("#2563eb"), stroke: none)
      // element pt_52
      circle((-1, 4.8), radius: 0.154, fill: rgb("#b65a00"), stroke: none)
      // element pt_53
      circle((1, 4.8), radius: 0.154, fill: rgb("#b65a00"), stroke: none)
      // element pt_54
      circle((3, 4.8), radius: 0.154, fill: rgb("#2563eb"), stroke: none)
      // element pt_55
      circle((5, 4.8), radius: 0.154, fill: rgb("#2563eb"), stroke: none)
      // element txt_56
      // element txt_57
      // element txt_58
      // element txt_59
    }))))
    content((-7.4, 0), text(size: 9pt, fill: rgb("#000000"), "the person"))
    content((-7.4, 1.6), text(size: 9pt, fill: rgb("#000000"), "generation 1"))
    content((-7.4, 3.2), text(size: 9pt, fill: rgb("#000000"), "generation 2"))
    content((-7.4, 4.8), text(size: 9pt, fill: rgb("#000000"), "generation 3"))
  })
  ]
  
  #ubu-item(numbering("a)", 1), w: "a)")[How many different great-grandparents does this person have? Compare with $u( 3 )$.]
  #ubu-item(numbering("a)", 2), w: "a)")[In generation $4$, how many different ancestors do they have, if nobody else appears twice? Compare with $u( 4 )$.]]
  #ubu-item(numbering("1)", 4), w: "1)")[What does $u( n )$ really count? Explain the result of question 2).]

]


#place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
#block(width: 100%, sticky: true, above: 3.5em, below: 1em)[
  #text(fill: rgb("#fc8f1b"), weight: "bold", size: 1.15em)[#smallcaps[When growth runs away]]
  #v(-0.6em)
  #line(length: 100%, stroke: 1.2pt + rgb("#fc8f1b"))
]

#block(width: 100%, inset: 0pt, sticky: true, below: 0.3em)[
  #grid(
    columns: (auto, 1fr, auto),
    column-gutter: 0.5em,
    align: horizon,
    box(fill: rgb("#e8590c"), radius: 3pt, inset: (x: 6pt, y: 3pt))[#text(fill: white, weight: "bold")[7]],
    [#text(weight: "bold")[The Ponzi scheme \[guided\]]],
    []
  )
]
#block(width: 100%, inset: 0pt, above: 0.5em)[
  #show math.equation.where(block: false): set text(top-edge: "bounds", bottom-edge: "bounds")
  #let ubu-colle() = { let m = query(selector(<ubu-coupure>).before(here())); if m.len() == 0 { return true }; let d = m.last(); let w = if page.flipped { page.height } else { page.width }; type(w) != length or d.location().position().x + 2 * d.value > w }
  #let ubu-calcul(it) = context { let m = query(selector(<ubu-coupure>).before(here())); let t = if m.len() == 0 { measure(it) } else { measure(width: m.last().value, it) }; let h = if page.flipped { page.width } else { page.height }; block(breakable: type(h) == length and t.height > 0.55 * h, it) }
  #let ubu-item(num, body, w: "a)", tete: none, avant: ()) = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; let d = 0.5em; let devant = []; for (m, l) in avant.rev() { let r = d + measure(m).width; devant = [#h(-r)#m#h(d)] + devant; d += measure(l).width + 0.5em }; let ligne(x) = [#h(-n)#devant#box(width: n - 0.5em, align(end, num))#h(0.5em)#x]; pad(left: n, if tete == none { ligne(body) } else { block(sticky: ubu-colle(), ligne(tete)); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }
  #let ubu-item-bloc(num, body, w: "a)") = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; pad(left: n, { block(sticky: true, above: 0pt, below: 0pt, place(top + left, dx: -n, box(width: n - 0.5em, align(end, num)))); v(0pt, weak: true); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }
  #let ubu-replie(ligne, cols) = { let c = ligne.clusters(); let n = c.position(x => x != " "); let retrait = calc.min(n + 2, calc.quo(cols, 2)); let bornes = (); let i = 0; let place = cols; let mini = n; while c.len() - i > place { let k = place; while k > mini and c.at(i + k) != " " and c.at(i + k - 1) != " " { k -= 1 }; if k <= mini { k = place }; let fin = i + k; while fin > i and c.at(fin - 1) == " " { fin -= 1 }; bornes.push((i, fin)); i += k; while i < c.len() and c.at(i) == " " { i += 1 }; place = cols - retrait - 2; mini = 0 }; if i < c.len() { bornes.push((i, c.len())) }; (retrait, bornes) }
  #let ubu-plages(corps) = if corps.has("text") { ((corps.text, x => x),) } else if corps.has("children") { corps.children.map(ubu-plages).sum(default: ()) } else if corps.has("child") { let (f, styles) = (corps.func(), corps.styles); ubu-plages(corps.child).map(((t, g)) => (t, x => f(g(x), styles))) } else { () }
  #let ubu-tranche(plages, a, b) = { let i = 0; for (t, g) in plages { let c = t.clusters(); let (d, f) = (calc.max(a - i, 0), calc.min(b - i, c.len())); if d < f { g(c.slice(d, f).join()) }; i += c.len() } }
  #let ubu-code(it) = { show raw.line: l => if l.text.trim() == "" or l.text.len() > 4000 { l } else { box(layout(t => { if t.width.pt().is-infinite() { l } else { let cols = calc.max(8, calc.floor(t.width / measure("0" * 100).width * 100 + 0.001)); if l.text.clusters().len() <= cols { l } else { let plages = ubu-plages(l.body); if plages.map(p => p.at(0)).join() != l.text or plages.map(p => p.at(0).clusters().len()).sum() != l.text.clusters().len() { plages = ((l.text, x => x),) }; let (retrait, bornes) = ubu-replie(l.text, cols); if bornes.len() > 30 { l } else { bornes.map(((a, b)) => ubu-tranche(plages, a, b)).join([#linebreak()#(" " * retrait)#text(fill: luma(110))[↪]#(" ")]) } } } })) }; it }
  // ubumark: fin de l’en-tête
  #block(sticky: true, above: 0pt, below: 0pt)
  #v(0pt, weak: true)
  In Boston, in 1920, Charles Ponzi promised his investors a $50$ % gain in $45$ days. In reality, he invested almost nothing: he paid the first investors with the money of the next ones. This kind of scheme is illegal.
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  Here is an *imaginary* model. Each investor pays in $1 thin 000$ € once only, and receives $1 thin 500$ € one month later. The fraudster pays the investors of one month with the money of the new investors of the following month, exactly. Let $p( n )$ be the number of new investors in month $n$. In month $0$, there are $160$ investors: $p( 0 ) = 160$.
  ]
  
  #ubu-item(numbering("1)", 1), w: "1)", tete: [How it works.])[#ubu-item(numbering("a)", 1), w: "a)")[How much money does the fraudster receive in month $0$? How much must he pay back one month later?]
  #ubu-item(numbering("a)", 2), w: "a)")[How many new investors does he need in month $1$?]
  #ubu-item(numbering("a)", 3), w: "a)")[In the same way, work out $p( 2 )$ and $p( 3 )$.]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 2), w: "1)", tete: [A sequence.])[#ubu-item(numbering("a)", 1), w: "a)")[Explain why $1 thin 000 times p(n+1)=1 thin 500 times p(n)$. What type of sequence is $p$?]
  #ubu-item(numbering("a)", 2), w: "a)")[Express $p( n )$ in terms of $n$.]
  #ubu-item(numbering("a)", 3), w: "a)")[How many new investors are needed in month $12$ alone?]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 3), w: "1)", tete: [How far can it go? Use a calculator or a spreadsheet.])[#ubu-item(numbering("a)", 1), w: "a)")[Which is the first month when at least $100 thin 000$ new investors are needed, the population of a large town?]
  #ubu-item(numbering("a)", 2), w: "a)")[Which is the first month when at least $8$ billion are needed, roughly the population of the world?]
  #ubu-item(numbering("a)", 3), w: "a)")[In the end, the scheme collapses. Is this bad luck?]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 4), w: "1)", tete: [Who wins, who loses? Suppose that nobody comes in month $6$.])[#ubu-item(numbering("a)", 1), w: "a)")[Which investors are never paid? How many are there, and how much do they lose in total?]
  #ubu-item(numbering("a)", 2), w: "a)")[How many investors have been paid? How much have they gained in total?]
  #ubu-item(numbering("a)", 3), w: "a)")[Compare the total loss and the total gain. Where has the difference gone?]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 5), w: "1)", tete: [A more sensible promise? Another fraudster promises a gain of only $10$ % in one month. He also starts with $160$ investors. Let $q( n )$ be the number of new investors in month $n$.])[#ubu-item(numbering("a)", 1), w: "a)")[Explain why $q(n)=160 times 1.1^n$.]
  #ubu-item(numbering("a)", 2), w: "a)")[Which is the first month when at least $100 thin 000$ new investors are needed?]
  #ubu-item(numbering("a)", 3), w: "a)")[Compared with the first fraudster, what changes? What does not change?]]

]


#place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
#block(width: 100%, inset: 0pt, sticky: true, below: 0.3em)[
  #grid(
    columns: (auto, 1fr, auto),
    column-gutter: 0.5em,
    align: horizon,
    box(fill: rgb("#e8590c"), radius: 3pt, inset: (x: 6pt, y: 3pt))[#text(fill: white, weight: "bold")[8]],
    [#text(weight: "bold")[The Ponzi scheme \[autonomous\]]],
    []
  )
]
#block(width: 100%, inset: 0pt, above: 0.5em)[
  #show math.equation.where(block: false): set text(top-edge: "bounds", bottom-edge: "bounds")
  #let ubu-colle() = { let m = query(selector(<ubu-coupure>).before(here())); if m.len() == 0 { return true }; let d = m.last(); let w = if page.flipped { page.height } else { page.width }; type(w) != length or d.location().position().x + 2 * d.value > w }
  #let ubu-calcul(it) = context { let m = query(selector(<ubu-coupure>).before(here())); let t = if m.len() == 0 { measure(it) } else { measure(width: m.last().value, it) }; let h = if page.flipped { page.width } else { page.height }; block(breakable: type(h) == length and t.height > 0.55 * h, it) }
  #let ubu-item(num, body, w: "a)", tete: none, avant: ()) = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; let d = 0.5em; let devant = []; for (m, l) in avant.rev() { let r = d + measure(m).width; devant = [#h(-r)#m#h(d)] + devant; d += measure(l).width + 0.5em }; let ligne(x) = [#h(-n)#devant#box(width: n - 0.5em, align(end, num))#h(0.5em)#x]; pad(left: n, if tete == none { ligne(body) } else { block(sticky: ubu-colle(), ligne(tete)); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }
  #let ubu-item-bloc(num, body, w: "a)") = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; pad(left: n, { block(sticky: true, above: 0pt, below: 0pt, place(top + left, dx: -n, box(width: n - 0.5em, align(end, num)))); v(0pt, weak: true); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }
  #let ubu-replie(ligne, cols) = { let c = ligne.clusters(); let n = c.position(x => x != " "); let retrait = calc.min(n + 2, calc.quo(cols, 2)); let bornes = (); let i = 0; let place = cols; let mini = n; while c.len() - i > place { let k = place; while k > mini and c.at(i + k) != " " and c.at(i + k - 1) != " " { k -= 1 }; if k <= mini { k = place }; let fin = i + k; while fin > i and c.at(fin - 1) == " " { fin -= 1 }; bornes.push((i, fin)); i += k; while i < c.len() and c.at(i) == " " { i += 1 }; place = cols - retrait - 2; mini = 0 }; if i < c.len() { bornes.push((i, c.len())) }; (retrait, bornes) }
  #let ubu-plages(corps) = if corps.has("text") { ((corps.text, x => x),) } else if corps.has("children") { corps.children.map(ubu-plages).sum(default: ()) } else if corps.has("child") { let (f, styles) = (corps.func(), corps.styles); ubu-plages(corps.child).map(((t, g)) => (t, x => f(g(x), styles))) } else { () }
  #let ubu-tranche(plages, a, b) = { let i = 0; for (t, g) in plages { let c = t.clusters(); let (d, f) = (calc.max(a - i, 0), calc.min(b - i, c.len())); if d < f { g(c.slice(d, f).join()) }; i += c.len() } }
  #let ubu-code(it) = { show raw.line: l => if l.text.trim() == "" or l.text.len() > 4000 { l } else { box(layout(t => { if t.width.pt().is-infinite() { l } else { let cols = calc.max(8, calc.floor(t.width / measure("0" * 100).width * 100 + 0.001)); if l.text.clusters().len() <= cols { l } else { let plages = ubu-plages(l.body); if plages.map(p => p.at(0)).join() != l.text or plages.map(p => p.at(0).clusters().len()).sum() != l.text.clusters().len() { plages = ((l.text, x => x),) }; let (retrait, bornes) = ubu-replie(l.text, cols); if bornes.len() > 30 { l } else { bornes.map(((a, b)) => ubu-tranche(plages, a, b)).join([#linebreak()#(" " * retrait)#text(fill: luma(110))[↪]#(" ")]) } } } })) }; it }
  // ubumark: fin de l’en-tête
  #block(sticky: true, above: 0pt, below: 0pt)
  #v(0pt, weak: true)
  In Boston, in 1920, Charles Ponzi promised his investors a $50$ % gain in $45$ days. In reality, he invested almost nothing: he paid the first investors with the money of the next ones. This kind of scheme is illegal.
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  Here is an *imaginary* model. Each investor pays in $1 thin 000$ € once only, and receives $1 thin 500$ € one month later. The fraudster pays the investors of one month with the money of the new investors of the following month, exactly. Let $p( n )$ be the number of new investors in month $n$. In month $0$, there are $160$ investors: $p( 0 ) = 160$.
  ]
  
  #ubu-item(numbering("1)", 1), w: "1)")[Show that the sequence $p$ is geometric. Give its common ratio, then express $p( n )$ in terms of $n$.]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 2), w: "1)", tete: [Using a calculator or a spreadsheet, find the first month when the scheme needs:])[#ubu-item(numbering("a)", 1), w: "a)")[at least $100 thin 000$ new investors, the population of a large town;]
  #ubu-item(numbering("a)", 2), w: "a)")[at least $8$ billion new investors, roughly the population of the world. What can you conclude?]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 3), w: "1)", tete: [Suppose that nobody comes in month $6$.])[#ubu-item(numbering("a)", 1), w: "a)")[How many investors lose their money? How much do they lose in total?]
  #ubu-item(numbering("a)", 2), w: "a)")[How much have the other investors gained in total? Where has the difference gone?]]
  #ubu-item(numbering("1)", 4), w: "1)")[Another fraudster promises a gain of only $10$ % in one month. He also starts with $160$ investors. Let $q( n )$ be the number of new investors in month $n$. Express $q( n )$ in terms of $n$, then find the first month when at least $100 thin 000$ new investors are needed. Is this scheme any safer?]

]


#place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
#block(width: 100%, inset: 0pt, sticky: true, below: 0.3em)[
  #grid(
    columns: (auto, 1fr, auto),
    column-gutter: 0.5em,
    align: horizon,
    box(fill: rgb("#e8590c"), radius: 3pt, inset: (x: 6pt, y: 3pt))[#text(fill: white, weight: "bold")[9]],
    [#text(weight: "bold")[Malthus: population and resources \[guided\]]],
    []
  )
]
#block(width: 100%, inset: 0pt, above: 0.5em)[
  #show math.equation.where(block: false): set text(top-edge: "bounds", bottom-edge: "bounds")
  #let ubu-colle() = { let m = query(selector(<ubu-coupure>).before(here())); if m.len() == 0 { return true }; let d = m.last(); let w = if page.flipped { page.height } else { page.width }; type(w) != length or d.location().position().x + 2 * d.value > w }
  #let ubu-calcul(it) = context { let m = query(selector(<ubu-coupure>).before(here())); let t = if m.len() == 0 { measure(it) } else { measure(width: m.last().value, it) }; let h = if page.flipped { page.width } else { page.height }; block(breakable: type(h) == length and t.height > 0.55 * h, it) }
  #let ubu-item(num, body, w: "a)", tete: none, avant: ()) = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; let d = 0.5em; let devant = []; for (m, l) in avant.rev() { let r = d + measure(m).width; devant = [#h(-r)#m#h(d)] + devant; d += measure(l).width + 0.5em }; let ligne(x) = [#h(-n)#devant#box(width: n - 0.5em, align(end, num))#h(0.5em)#x]; pad(left: n, if tete == none { ligne(body) } else { block(sticky: ubu-colle(), ligne(tete)); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }
  #let ubu-item-bloc(num, body, w: "a)") = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; pad(left: n, { block(sticky: true, above: 0pt, below: 0pt, place(top + left, dx: -n, box(width: n - 0.5em, align(end, num)))); v(0pt, weak: true); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }
  #let ubu-replie(ligne, cols) = { let c = ligne.clusters(); let n = c.position(x => x != " "); let retrait = calc.min(n + 2, calc.quo(cols, 2)); let bornes = (); let i = 0; let place = cols; let mini = n; while c.len() - i > place { let k = place; while k > mini and c.at(i + k) != " " and c.at(i + k - 1) != " " { k -= 1 }; if k <= mini { k = place }; let fin = i + k; while fin > i and c.at(fin - 1) == " " { fin -= 1 }; bornes.push((i, fin)); i += k; while i < c.len() and c.at(i) == " " { i += 1 }; place = cols - retrait - 2; mini = 0 }; if i < c.len() { bornes.push((i, c.len())) }; (retrait, bornes) }
  #let ubu-plages(corps) = if corps.has("text") { ((corps.text, x => x),) } else if corps.has("children") { corps.children.map(ubu-plages).sum(default: ()) } else if corps.has("child") { let (f, styles) = (corps.func(), corps.styles); ubu-plages(corps.child).map(((t, g)) => (t, x => f(g(x), styles))) } else { () }
  #let ubu-tranche(plages, a, b) = { let i = 0; for (t, g) in plages { let c = t.clusters(); let (d, f) = (calc.max(a - i, 0), calc.min(b - i, c.len())); if d < f { g(c.slice(d, f).join()) }; i += c.len() } }
  #let ubu-code(it) = { show raw.line: l => if l.text.trim() == "" or l.text.len() > 4000 { l } else { box(layout(t => { if t.width.pt().is-infinite() { l } else { let cols = calc.max(8, calc.floor(t.width / measure("0" * 100).width * 100 + 0.001)); if l.text.clusters().len() <= cols { l } else { let plages = ubu-plages(l.body); if plages.map(p => p.at(0)).join() != l.text or plages.map(p => p.at(0).clusters().len()).sum() != l.text.clusters().len() { plages = ((l.text, x => x),) }; let (retrait, bornes) = ubu-replie(l.text, cols); if bornes.len() > 30 { l } else { bornes.map(((a, b)) => ubu-tranche(plages, a, b)).join([#linebreak()#(" " * retrait)#text(fill: luma(110))[↪]#(" ")]) } } } })) }; it }
  // ubumark: fin de l’en-tête
  #block(sticky: true, above: 0pt, below: 0pt)
  #v(0pt, weak: true)
  In 1798, the English economist Thomas Malthus wrote that, if nothing slows it down, a population doubles every $25$ years. The food produced, on the other hand, only increases by the same amount every $25$ years.
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  We count in periods of $25$ years. At the start, the population is $1$ and the food is $1$: there is just enough to feed everyone. In each period, the population doubles and the food increases by $1$. After $n$ periods, let $p( n )$ be the population and $r( n )$ the food: there is enough to eat for $r( n )$ units of population.
  ]
  
  #ubu-item(numbering("1)", 1), w: "1)", tete: [Two sequences.])[#ubu-item(numbering("a)", 1), w: "a)")[Work out $p( n )$ and $r( n )$ for $n$ from $0$ to $4$.]
  #ubu-item(numbering("a)", 2), w: "a)")[What type of sequence is each one? Express $p( n )$ and $r( n )$ in terms of $n$.]
  #ubu-item(numbering("a)", 3), w: "a)")[On the same coordinate grid, plot both sequences for $n$ from $0$ to $5$. What do you notice?]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 2), w: "1)", tete: [Each person's share. Each person's share of food is $display(frac(r(n), p(n)))$. At the start, it is $1$.])[#ubu-item(numbering("a)", 1), w: "a)")[Work out this share for $n = 1$, $n = 2$ and $n = 4$.]
  #ubu-item(numbering("a)", 2), w: "a)")[Work out the population, the food and each person's share after $200$ years. Interpret the result.]
  #ubu-item(numbering("a)", 3), w: "a)")[Compare the population and the food after $300$ years.]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 3), w: "1)", tete: [An *imaginary* country. It has $10$ million inhabitants, and its population grows by $3$ % per year. It produces enough to feed $15$ million people, and every year enough to feed another $0.6$ million people. After $n$ years, let $a( n )$ be the population and $b( n )$ the number of people who can be fed, in millions.])[#ubu-item(numbering("a)", 1), w: "a)")[Explain why $a(n)=10 times 1.03^n$ and why $b( n ) = 15 + 0.6 n$.]
  #ubu-item(numbering("a)", 2), w: "a)")[With a spreadsheet or a calculator, fill in a table of values of $a( n )$ and $b( n )$. How does the gap between them change? After how many years is there not enough food for the first time?]
  #ubu-item(numbering("a)", 3), w: "a)")[The food at the start is doubled: $30$ million instead of $15$, with the same increase every year. How many extra years does this give?]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 4), w: "1)", tete: [What about real life? There were about $1$ billion people on Earth in $1800$ and $8$ billion in $2022$.])[#ubu-item(numbering("a)", 1), w: "a)")[If the population had doubled every $25$ years since $1800$, how many people would there be in $2025$?]
  #ubu-item(numbering("a)", 2), w: "a)")[To go from $1$ to $8$ billion, how many times did the population double? How many years did one doubling take, on average?]
  #ubu-item(numbering("a)", 3), w: "a)")[Give two reasons why Malthus's model did not describe what happened next.]]

]


#place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
#block(width: 100%, inset: 0pt, sticky: true, below: 0.3em)[
  #grid(
    columns: (auto, 1fr, auto),
    column-gutter: 0.5em,
    align: horizon,
    box(fill: rgb("#e8590c"), radius: 3pt, inset: (x: 6pt, y: 3pt))[#text(fill: white, weight: "bold")[10]],
    [#text(weight: "bold")[Malthus: population and resources \[autonomous\]]],
    []
  )
]
#block(width: 100%, inset: 0pt, above: 0.5em)[
  #show math.equation.where(block: false): set text(top-edge: "bounds", bottom-edge: "bounds")
  #let ubu-colle() = { let m = query(selector(<ubu-coupure>).before(here())); if m.len() == 0 { return true }; let d = m.last(); let w = if page.flipped { page.height } else { page.width }; type(w) != length or d.location().position().x + 2 * d.value > w }
  #let ubu-calcul(it) = context { let m = query(selector(<ubu-coupure>).before(here())); let t = if m.len() == 0 { measure(it) } else { measure(width: m.last().value, it) }; let h = if page.flipped { page.width } else { page.height }; block(breakable: type(h) == length and t.height > 0.55 * h, it) }
  #let ubu-item(num, body, w: "a)", tete: none, avant: ()) = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; let d = 0.5em; let devant = []; for (m, l) in avant.rev() { let r = d + measure(m).width; devant = [#h(-r)#m#h(d)] + devant; d += measure(l).width + 0.5em }; let ligne(x) = [#h(-n)#devant#box(width: n - 0.5em, align(end, num))#h(0.5em)#x]; pad(left: n, if tete == none { ligne(body) } else { block(sticky: ubu-colle(), ligne(tete)); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }
  #let ubu-item-bloc(num, body, w: "a)") = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; pad(left: n, { block(sticky: true, above: 0pt, below: 0pt, place(top + left, dx: -n, box(width: n - 0.5em, align(end, num)))); v(0pt, weak: true); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }
  #let ubu-replie(ligne, cols) = { let c = ligne.clusters(); let n = c.position(x => x != " "); let retrait = calc.min(n + 2, calc.quo(cols, 2)); let bornes = (); let i = 0; let place = cols; let mini = n; while c.len() - i > place { let k = place; while k > mini and c.at(i + k) != " " and c.at(i + k - 1) != " " { k -= 1 }; if k <= mini { k = place }; let fin = i + k; while fin > i and c.at(fin - 1) == " " { fin -= 1 }; bornes.push((i, fin)); i += k; while i < c.len() and c.at(i) == " " { i += 1 }; place = cols - retrait - 2; mini = 0 }; if i < c.len() { bornes.push((i, c.len())) }; (retrait, bornes) }
  #let ubu-plages(corps) = if corps.has("text") { ((corps.text, x => x),) } else if corps.has("children") { corps.children.map(ubu-plages).sum(default: ()) } else if corps.has("child") { let (f, styles) = (corps.func(), corps.styles); ubu-plages(corps.child).map(((t, g)) => (t, x => f(g(x), styles))) } else { () }
  #let ubu-tranche(plages, a, b) = { let i = 0; for (t, g) in plages { let c = t.clusters(); let (d, f) = (calc.max(a - i, 0), calc.min(b - i, c.len())); if d < f { g(c.slice(d, f).join()) }; i += c.len() } }
  #let ubu-code(it) = { show raw.line: l => if l.text.trim() == "" or l.text.len() > 4000 { l } else { box(layout(t => { if t.width.pt().is-infinite() { l } else { let cols = calc.max(8, calc.floor(t.width / measure("0" * 100).width * 100 + 0.001)); if l.text.clusters().len() <= cols { l } else { let plages = ubu-plages(l.body); if plages.map(p => p.at(0)).join() != l.text or plages.map(p => p.at(0).clusters().len()).sum() != l.text.clusters().len() { plages = ((l.text, x => x),) }; let (retrait, bornes) = ubu-replie(l.text, cols); if bornes.len() > 30 { l } else { bornes.map(((a, b)) => ubu-tranche(plages, a, b)).join([#linebreak()#(" " * retrait)#text(fill: luma(110))[↪]#(" ")]) } } } })) }; it }
  // ubumark: fin de l’en-tête
  #block(sticky: true, above: 0pt, below: 0pt)
  #v(0pt, weak: true)
  In 1798, the English economist Thomas Malthus wrote that, if nothing slows it down, a population doubles every $25$ years. The food produced, on the other hand, only increases by the same amount every $25$ years.
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  We count in periods of $25$ years. At the start, the population is $1$ and the food is $1$: there is just enough to feed everyone. In each period, the population doubles and the food increases by $1$. After $n$ periods, let $p( n )$ be the population and $r( n )$ the food: there is enough to eat for $r( n )$ units of population.
  ]
  
  #ubu-item(numbering("1)", 1), w: "1)")[What type of sequence is each one? Express $p( n )$ and $r( n )$ in terms of $n$.]
  #ubu-item(numbering("1)", 2), w: "1)")[Each person's share of food is $display(frac(r(n), p(n)))$. At the start, it is $1$. Work out this share after $200$ years and interpret the result.]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 3), w: "1)", tete: [An *imaginary* country has $10$ million inhabitants, and its population grows by $3$ % per year. It produces enough to feed $15$ million people, and every year enough to feed another $0.6$ million people. After $n$ years, let $a( n )$ be the population and $b( n )$ the number of people who can be fed, in millions.])[#ubu-item(numbering("a)", 1), w: "a)")[Express $a( n )$ and $b( n )$ in terms of $n$.]
  #ubu-item(numbering("a)", 2), w: "a)")[With a spreadsheet or a calculator, find after how many years there is not enough food for the first time.]
  #ubu-item(numbering("a)", 3), w: "a)")[The food at the start is doubled: $30$ million instead of $15$, with the same increase every year. How many extra years does this give?]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 4), w: "1)", tete: [There were about $1$ billion people on Earth in $1800$ and $8$ billion in $2022$.])[#ubu-item(numbering("a)", 1), w: "a)")[If the population had doubled every $25$ years since $1800$, how many people would there be in $2025$?]
  #ubu-item(numbering("a)", 2), w: "a)")[Give two reasons why Malthus's model did not describe what happened next.]]

]


#place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
#block(width: 100%, inset: 0pt, sticky: true, below: 0.3em)[
  #grid(
    columns: (auto, 1fr, auto),
    column-gutter: 0.5em,
    align: horizon,
    box(fill: rgb("#e8590c"), radius: 3pt, inset: (x: 6pt, y: 3pt))[#text(fill: white, weight: "bold")[11]],
    [#text(weight: "bold")[The R0 of an epidemic \[guided\]]],
    []
  )
]
#block(width: 100%, inset: 0pt, above: 0.5em)[
  #show math.equation.where(block: false): set text(top-edge: "bounds", bottom-edge: "bounds")
  #let ubu-colle() = { let m = query(selector(<ubu-coupure>).before(here())); if m.len() == 0 { return true }; let d = m.last(); let w = if page.flipped { page.height } else { page.width }; type(w) != length or d.location().position().x + 2 * d.value > w }
  #let ubu-calcul(it) = context { let m = query(selector(<ubu-coupure>).before(here())); let t = if m.len() == 0 { measure(it) } else { measure(width: m.last().value, it) }; let h = if page.flipped { page.width } else { page.height }; block(breakable: type(h) == length and t.height > 0.55 * h, it) }
  #let ubu-item(num, body, w: "a)", tete: none, avant: ()) = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; let d = 0.5em; let devant = []; for (m, l) in avant.rev() { let r = d + measure(m).width; devant = [#h(-r)#m#h(d)] + devant; d += measure(l).width + 0.5em }; let ligne(x) = [#h(-n)#devant#box(width: n - 0.5em, align(end, num))#h(0.5em)#x]; pad(left: n, if tete == none { ligne(body) } else { block(sticky: ubu-colle(), ligne(tete)); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }
  #let ubu-item-bloc(num, body, w: "a)") = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; pad(left: n, { block(sticky: true, above: 0pt, below: 0pt, place(top + left, dx: -n, box(width: n - 0.5em, align(end, num)))); v(0pt, weak: true); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }
  #let ubu-replie(ligne, cols) = { let c = ligne.clusters(); let n = c.position(x => x != " "); let retrait = calc.min(n + 2, calc.quo(cols, 2)); let bornes = (); let i = 0; let place = cols; let mini = n; while c.len() - i > place { let k = place; while k > mini and c.at(i + k) != " " and c.at(i + k - 1) != " " { k -= 1 }; if k <= mini { k = place }; let fin = i + k; while fin > i and c.at(fin - 1) == " " { fin -= 1 }; bornes.push((i, fin)); i += k; while i < c.len() and c.at(i) == " " { i += 1 }; place = cols - retrait - 2; mini = 0 }; if i < c.len() { bornes.push((i, c.len())) }; (retrait, bornes) }
  #let ubu-plages(corps) = if corps.has("text") { ((corps.text, x => x),) } else if corps.has("children") { corps.children.map(ubu-plages).sum(default: ()) } else if corps.has("child") { let (f, styles) = (corps.func(), corps.styles); ubu-plages(corps.child).map(((t, g)) => (t, x => f(g(x), styles))) } else { () }
  #let ubu-tranche(plages, a, b) = { let i = 0; for (t, g) in plages { let c = t.clusters(); let (d, f) = (calc.max(a - i, 0), calc.min(b - i, c.len())); if d < f { g(c.slice(d, f).join()) }; i += c.len() } }
  #let ubu-code(it) = { show raw.line: l => if l.text.trim() == "" or l.text.len() > 4000 { l } else { box(layout(t => { if t.width.pt().is-infinite() { l } else { let cols = calc.max(8, calc.floor(t.width / measure("0" * 100).width * 100 + 0.001)); if l.text.clusters().len() <= cols { l } else { let plages = ubu-plages(l.body); if plages.map(p => p.at(0)).join() != l.text or plages.map(p => p.at(0).clusters().len()).sum() != l.text.clusters().len() { plages = ((l.text, x => x),) }; let (retrait, bornes) = ubu-replie(l.text, cols); if bornes.len() > 30 { l } else { bornes.map(((a, b)) => ubu-tranche(plages, a, b)).join([#linebreak()#(" " * retrait)#text(fill: luma(110))[↪]#(" ")]) } } } })) }; it }
  // ubumark: fin de l’en-tête
  #block(sticky: true, above: 0pt, below: 0pt)
  #v(0pt, weak: true)
  At the beginning of an epidemic, nobody is protected. The number $R_0$ is the average number of people that one infected person infects. We study an *imaginary* disease for which $R_0=3$. There are $10$ first cases: this is generation $0$. The cases of one generation infect the next one within $5$ days. Let $c( n )$ be the number of new cases in generation $n$. So $c( 0 ) = 10$.
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  The figure shows the first two generations that come from a single case.
  ]
  
  #import "@preview/cetz:0.3.0"
  
  #align(center)[
  #cetz.canvas({
    import cetz.draw: *
    scale(x: 0.5804, y: 0.5804)
    rect((-1.6, -5.2), (9.6, 4.2), stroke: none)
    content((-1.6, 4.2), anchor: "north-west", box(width: 6.5cm, height: 5.456cm, clip: true, place(top + left, dx: -1cm, dy: -1cm, cetz.canvas({
      import cetz.draw: *
      scale(x: 0.5804, y: 0.5804)
      rect((-3.323, -6.923), (11.323, 5.923), stroke: none)
      // element seg_3
      line((0, 0), (4, 2.7), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_6
      line((0, 0), (4, 0), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_9
      line((0, 0), (4, -2.7), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_12
      line((4, 2.7), (8, 3.6), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_15
      line((4, 2.7), (8, 2.7), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_18
      line((4, 2.7), (8, 1.8), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_21
      line((4, 0), (8, 0.9), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_24
      line((4, 0), (8, 0), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_27
      line((4, 0), (8, -0.9), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_30
      line((4, -2.7), (8, -1.8), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_33
      line((4, -2.7), (8, -2.7), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_36
      line((4, -2.7), (8, -3.6), stroke: rgb("#6c727e") + 1.5pt)
      // element pt_37
      circle((0, 0), radius: 0.138, fill: rgb("#dc2626"), stroke: none)
      // element pt_38
      circle((4, 2.7), radius: 0.138, fill: rgb("#b65a00"), stroke: none)
      // element pt_39
      circle((4, 0), radius: 0.138, fill: rgb("#b65a00"), stroke: none)
      // element pt_40
      circle((4, -2.7), radius: 0.138, fill: rgb("#b65a00"), stroke: none)
      // element pt_41
      circle((8, 3.6), radius: 0.138, fill: rgb("#2563eb"), stroke: none)
      // element pt_42
      circle((8, 2.7), radius: 0.138, fill: rgb("#2563eb"), stroke: none)
      // element pt_43
      circle((8, 1.8), radius: 0.138, fill: rgb("#2563eb"), stroke: none)
      // element pt_44
      circle((8, 0.9), radius: 0.138, fill: rgb("#2563eb"), stroke: none)
      // element pt_45
      circle((8, 0), radius: 0.138, fill: rgb("#2563eb"), stroke: none)
      // element pt_46
      circle((8, -0.9), radius: 0.138, fill: rgb("#2563eb"), stroke: none)
      // element pt_47
      circle((8, -1.8), radius: 0.138, fill: rgb("#2563eb"), stroke: none)
      // element pt_48
      circle((8, -2.7), radius: 0.138, fill: rgb("#2563eb"), stroke: none)
      // element pt_49
      circle((8, -3.6), radius: 0.138, fill: rgb("#2563eb"), stroke: none)
      // element txt_50
      // element txt_51
      // element txt_52
    }))))
    content((0, -4.6), text(size: 9pt, fill: rgb("#000000"), "generation 0"))
    content((4, -4.6), text(size: 9pt, fill: rgb("#000000"), "generation 1"))
    content((8, -4.6), text(size: 9pt, fill: rgb("#000000"), "generation 2"))
  })
  ]
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 1), w: "1)", tete: [The start.])[#ubu-item(numbering("a)", 1), w: "a)")[Work out $c( 1 )$, $c( 2 )$ and $c( 3 )$.]
  #ubu-item(numbering("a)", 2), w: "a)")[What type of sequence is $c$? Express $c( n )$ in terms of $n$.]
  #ubu-item(numbering("a)", 3), w: "a)")[How many new cases are there after $30$ days?]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 2), w: "1)", tete: [A model for the beginning only.])[#ubu-item(numbering("a)", 1), w: "a)")[With a calculator, find the first generation with at least one million new cases. After how many days is this?]
  #ubu-item(numbering("a)", 2), w: "a)")[Work out $c( 15 )$. Compare with the population of France, about $69$ million people.]
  #ubu-item(numbering("a)", 3), w: "a)")[Why does this model stop being true after some time?]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 3), w: "1)", tete: [The threshold $1$. After some measures, each infected person now infects only $0.8$ people on average. There are then $1 thin 000$ cases. Let $d( n )$ be the number of new cases $n$ generations later. So $d(0)=1 thin 000$.])[#ubu-item(numbering("a)", 1), w: "a)")[What does this number $0.8$ mean? Answer by imagining a group of $10$ infected people.]
  #ubu-item(numbering("a)", 2), w: "a)")[Express $d( n )$ in terms of $n$. Is the sequence $d$ increasing or decreasing? What would happen if each infected person infected exactly $1$ person?]
  #ubu-item(numbering("a)", 3), w: "a)")[With a calculator, find the first generation with fewer than $10$ new cases. After how many days is this?]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 4), w: "1)", tete: [Protecting one another. A fraction $x$ of the population is protected: these people are vaccinated or have already recovered. We assume that their protection is total. An infected person then infects only $R_0 times (1-x)$ people on average.])[#ubu-item(numbering("a)", 1), w: "a)")[With $R_0=3$, work out this number when $50$ % of people are protected, then $70$ %. Does the epidemic decline?]
  #ubu-item(numbering("a)", 2), w: "a)")[Above what fraction of protected people does the epidemic decline?]
  #ubu-item(numbering("a)", 3), w: "a)")[For measles, $R_0$ is close to $15$. Answer the same question. What do you notice?]]

]


#place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
#block(width: 100%, inset: 0pt, sticky: true, below: 0.3em)[
  #grid(
    columns: (auto, 1fr, auto),
    column-gutter: 0.5em,
    align: horizon,
    box(fill: rgb("#e8590c"), radius: 3pt, inset: (x: 6pt, y: 3pt))[#text(fill: white, weight: "bold")[12]],
    [#text(weight: "bold")[The R0 of an epidemic \[autonomous\]]],
    []
  )
]
#block(width: 100%, inset: 0pt, above: 0.5em)[
  #show math.equation.where(block: false): set text(top-edge: "bounds", bottom-edge: "bounds")
  #let ubu-colle() = { let m = query(selector(<ubu-coupure>).before(here())); if m.len() == 0 { return true }; let d = m.last(); let w = if page.flipped { page.height } else { page.width }; type(w) != length or d.location().position().x + 2 * d.value > w }
  #let ubu-calcul(it) = context { let m = query(selector(<ubu-coupure>).before(here())); let t = if m.len() == 0 { measure(it) } else { measure(width: m.last().value, it) }; let h = if page.flipped { page.width } else { page.height }; block(breakable: type(h) == length and t.height > 0.55 * h, it) }
  #let ubu-item(num, body, w: "a)", tete: none, avant: ()) = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; let d = 0.5em; let devant = []; for (m, l) in avant.rev() { let r = d + measure(m).width; devant = [#h(-r)#m#h(d)] + devant; d += measure(l).width + 0.5em }; let ligne(x) = [#h(-n)#devant#box(width: n - 0.5em, align(end, num))#h(0.5em)#x]; pad(left: n, if tete == none { ligne(body) } else { block(sticky: ubu-colle(), ligne(tete)); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }
  #let ubu-item-bloc(num, body, w: "a)") = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; pad(left: n, { block(sticky: true, above: 0pt, below: 0pt, place(top + left, dx: -n, box(width: n - 0.5em, align(end, num)))); v(0pt, weak: true); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }
  #let ubu-replie(ligne, cols) = { let c = ligne.clusters(); let n = c.position(x => x != " "); let retrait = calc.min(n + 2, calc.quo(cols, 2)); let bornes = (); let i = 0; let place = cols; let mini = n; while c.len() - i > place { let k = place; while k > mini and c.at(i + k) != " " and c.at(i + k - 1) != " " { k -= 1 }; if k <= mini { k = place }; let fin = i + k; while fin > i and c.at(fin - 1) == " " { fin -= 1 }; bornes.push((i, fin)); i += k; while i < c.len() and c.at(i) == " " { i += 1 }; place = cols - retrait - 2; mini = 0 }; if i < c.len() { bornes.push((i, c.len())) }; (retrait, bornes) }
  #let ubu-plages(corps) = if corps.has("text") { ((corps.text, x => x),) } else if corps.has("children") { corps.children.map(ubu-plages).sum(default: ()) } else if corps.has("child") { let (f, styles) = (corps.func(), corps.styles); ubu-plages(corps.child).map(((t, g)) => (t, x => f(g(x), styles))) } else { () }
  #let ubu-tranche(plages, a, b) = { let i = 0; for (t, g) in plages { let c = t.clusters(); let (d, f) = (calc.max(a - i, 0), calc.min(b - i, c.len())); if d < f { g(c.slice(d, f).join()) }; i += c.len() } }
  #let ubu-code(it) = { show raw.line: l => if l.text.trim() == "" or l.text.len() > 4000 { l } else { box(layout(t => { if t.width.pt().is-infinite() { l } else { let cols = calc.max(8, calc.floor(t.width / measure("0" * 100).width * 100 + 0.001)); if l.text.clusters().len() <= cols { l } else { let plages = ubu-plages(l.body); if plages.map(p => p.at(0)).join() != l.text or plages.map(p => p.at(0).clusters().len()).sum() != l.text.clusters().len() { plages = ((l.text, x => x),) }; let (retrait, bornes) = ubu-replie(l.text, cols); if bornes.len() > 30 { l } else { bornes.map(((a, b)) => ubu-tranche(plages, a, b)).join([#linebreak()#(" " * retrait)#text(fill: luma(110))[↪]#(" ")]) } } } })) }; it }
  // ubumark: fin de l’en-tête
  #block(sticky: true, above: 0pt, below: 0pt)
  #v(0pt, weak: true)
  At the beginning of an epidemic, nobody is protected. The number $R_0$ is the average number of people that one infected person infects. We study an *imaginary* disease for which $R_0=3$. There are $10$ first cases: this is generation $0$. The cases of one generation infect the next one within $5$ days. Let $c( n )$ be the number of new cases in generation $n$. So $c( 0 ) = 10$.
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  The figure shows the first two generations that come from a single case.
  ]
  
  #import "@preview/cetz:0.3.0"
  
  #align(center)[
  #cetz.canvas({
    import cetz.draw: *
    scale(x: 0.5804, y: 0.5804)
    rect((-1.6, -5.2), (9.6, 4.2), stroke: none)
    content((-1.6, 4.2), anchor: "north-west", box(width: 6.5cm, height: 5.456cm, clip: true, place(top + left, dx: -1cm, dy: -1cm, cetz.canvas({
      import cetz.draw: *
      scale(x: 0.5804, y: 0.5804)
      rect((-3.323, -6.923), (11.323, 5.923), stroke: none)
      // element seg_3
      line((0, 0), (4, 2.7), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_6
      line((0, 0), (4, 0), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_9
      line((0, 0), (4, -2.7), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_12
      line((4, 2.7), (8, 3.6), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_15
      line((4, 2.7), (8, 2.7), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_18
      line((4, 2.7), (8, 1.8), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_21
      line((4, 0), (8, 0.9), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_24
      line((4, 0), (8, 0), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_27
      line((4, 0), (8, -0.9), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_30
      line((4, -2.7), (8, -1.8), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_33
      line((4, -2.7), (8, -2.7), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_36
      line((4, -2.7), (8, -3.6), stroke: rgb("#6c727e") + 1.5pt)
      // element pt_37
      circle((0, 0), radius: 0.138, fill: rgb("#dc2626"), stroke: none)
      // element pt_38
      circle((4, 2.7), radius: 0.138, fill: rgb("#b65a00"), stroke: none)
      // element pt_39
      circle((4, 0), radius: 0.138, fill: rgb("#b65a00"), stroke: none)
      // element pt_40
      circle((4, -2.7), radius: 0.138, fill: rgb("#b65a00"), stroke: none)
      // element pt_41
      circle((8, 3.6), radius: 0.138, fill: rgb("#2563eb"), stroke: none)
      // element pt_42
      circle((8, 2.7), radius: 0.138, fill: rgb("#2563eb"), stroke: none)
      // element pt_43
      circle((8, 1.8), radius: 0.138, fill: rgb("#2563eb"), stroke: none)
      // element pt_44
      circle((8, 0.9), radius: 0.138, fill: rgb("#2563eb"), stroke: none)
      // element pt_45
      circle((8, 0), radius: 0.138, fill: rgb("#2563eb"), stroke: none)
      // element pt_46
      circle((8, -0.9), radius: 0.138, fill: rgb("#2563eb"), stroke: none)
      // element pt_47
      circle((8, -1.8), radius: 0.138, fill: rgb("#2563eb"), stroke: none)
      // element pt_48
      circle((8, -2.7), radius: 0.138, fill: rgb("#2563eb"), stroke: none)
      // element pt_49
      circle((8, -3.6), radius: 0.138, fill: rgb("#2563eb"), stroke: none)
      // element txt_50
      // element txt_51
      // element txt_52
    }))))
    content((0, -4.6), text(size: 9pt, fill: rgb("#000000"), "generation 0"))
    content((4, -4.6), text(size: 9pt, fill: rgb("#000000"), "generation 1"))
    content((8, -4.6), text(size: 9pt, fill: rgb("#000000"), "generation 2"))
  })
  ]
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 1), w: "1)", tete: [The start.])[#ubu-item(numbering("a)", 1), w: "a)")[What type of sequence is $c$? Express $c( n )$ in terms of $n$.]
  #ubu-item(numbering("a)", 2), w: "a)")[How many new cases are there after $30$ days?]
  #ubu-item(numbering("a)", 3), w: "a)")[With a calculator, find the first generation with at least one million new cases. After how many days is this?]]
  #ubu-item(numbering("1)", 2), w: "1)")[Work out $c( 15 )$. Compare with the population of France, about $69$ million people. Why does this model stop being true after some time?]
  #ubu-item(numbering("1)", 3), w: "1)")[After some measures, each infected person now infects only $0.8$ people on average. There are then $1 thin 000$ cases. Let $d( n )$ be the number of new cases $n$ generations later. So $d(0)=1 thin 000$. After how many days does a generation have fewer than $10$ new cases for the first time?]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 4), w: "1)", tete: [A fraction $x$ of the population is protected: these people are vaccinated or have already recovered. We assume that their protection is total. An infected person then infects only $R_0 times (1-x)$ people on average. The epidemic declines when this number is less than $1$.])[#ubu-item(numbering("a)", 1), w: "a)")[With $R_0=3$, above what fraction of protected people does the epidemic decline?]
  #ubu-item(numbering("a)", 2), w: "a)")[For measles, $R_0$ is close to $15$. Answer the same question. What do you notice?]]

]



