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
      [Loi binomiale · Grands classiques],
      counter(page).display("1 / 1", both: true),
      if counter(page).get().first() > 1 [#box(height: 0.9em, baseline: 0.1em, image(bytes("<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 10 10\"><title>Gidouille</title><path d=\"M5 5L5.018 4.999L5.036 4.995L5.054 4.989L5.071 4.98L5.086 4.969L5.101 4.956L5.114 4.941L5.125 4.924L5.135 4.905L5.142 4.885L5.148 4.863L5.151 4.84L5.151 4.816L5.149 4.791L5.144 4.766L5.136 4.74L5.125 4.715L5.112 4.69L5.095 4.665L5.076 4.641L5.054 4.619L5.03 4.598L5.002 4.578L4.972 4.561L4.94 4.546L4.906 4.533L4.869 4.523L4.831 4.515L4.791 4.511L4.75 4.51L4.708 4.512L4.665 4.518L4.622 4.528L4.578 4.541L4.535 4.558L4.491 4.579L4.449 4.604L4.408 4.633L4.368 4.665L4.33 4.702L4.294 4.742L4.261 4.785L4.23 4.832L4.202 4.882L4.178 4.935L4.157 4.991L4.14 5.05L4.127 5.11L4.118 5.173L4.115 5.237L4.115 5.303L4.121 5.369L4.132 5.437L4.148 5.504L4.169 5.571L4.195 5.638L4.227 5.703L4.264 5.767L4.306 5.83L4.353 5.89L4.406 5.947L4.463 6.002L4.525 6.053L4.591 6.1L4.662 6.143L4.736 6.181L4.814 6.214L4.896 6.242L4.98 6.265L5.067 6.282L5.156 6.292L5.247 6.297L5.34 6.295L5.433 6.286L5.526 6.27L5.62 6.248L5.712 6.219L5.804 6.183L5.894 6.14L5.981 6.09L6.066 6.033L6.148 5.97L6.226 5.901L6.3 5.825L6.369 5.744L6.434 5.656L6.492 5.564L6.544 5.466L6.59 5.364L6.63 5.258L6.662 5.148L6.686 5.035L6.703 4.92L6.712 4.802L6.713 4.683L6.705 4.562L6.688 4.442L6.663 4.321L6.63 4.202L6.588 4.083L6.537 3.967L6.478 3.854L6.41 3.744L6.334 3.638L6.25 3.536L6.159 3.44L6.06 3.349L5.954 3.265L5.841 3.187L5.723 3.117L5.598 3.055L5.469 3.001L5.335 2.956L5.197 2.919L5.055 2.892L4.911 2.875L4.765 2.868L4.617 2.871L4.469 2.884L4.32 2.908L4.173 2.942L4.027 2.986L3.883 3.041L3.742 3.106L3.605 3.182L3.472 3.267L3.345 3.362L3.224 3.467L3.109 3.58L3.001 3.702L2.901 3.832L2.81 3.97L2.728 4.114L2.656 4.265L2.593 4.422L2.542 4.584L2.501 4.751L2.471 4.921L2.453 5.093L2.447 5.268L2.453 5.444L2.472 5.621L2.502 5.797L2.545 5.972L2.601 6.144L2.668 6.314L2.747 6.48L2.839 6.64L2.942 6.796L3.055 6.945L3.18 7.086L3.315 7.22L3.46 7.344L3.614 7.46L3.777 7.565L3.947 7.659L4.125 7.742L4.309 7.813L4.499 7.872L4.693 7.917L4.892 7.95L5.093 7.969L5.297 7.974L5.501 7.965L5.706 7.941L5.91 7.904L6.112 7.853L6.311 7.787L6.507 7.707L6.697 7.614L6.882 7.507L7.06 7.387L7.231 7.254L7.393 7.11L7.545 6.953L7.688 6.786L7.819 6.608L7.938 6.42L8.045 6.224L8.138 6.02L8.218 5.808L8.284 5.591L8.335 5.368L8.37 5.141L8.391 4.911L8.395 4.679L8.383 4.446L8.356 4.213L8.312 3.981L8.252 3.752L8.176 3.526L8.085 3.304L7.978 3.088L7.855 2.879L7.718 2.678L7.567 2.486L7.403 2.303L7.225 2.132L7.035 1.972L6.833 1.825L6.621 1.691L6.399 1.571L6.169 1.467L5.93 1.377L5.685 1.305L5.434 1.248L5.179 1.209L4.92 1.188L4.659 1.184L4.398 1.197L4.136 1.229L3.877 1.279L3.62 1.347L3.367 1.433L3.119 1.536L2.878 1.656L2.645 1.794L2.42 1.947L2.206 2.117L2.003 2.301L1.812 2.5L1.634 2.712L1.47 2.937L1.322 3.174L1.189 3.421L1.073 3.678L0.975 3.944L0.894 4.217L0.832 4.496L0.789 4.779L0.766 5.067L0.762 5.356L0.777 5.646L0.813 5.936L0.869 6.224L0.945 6.508L1.04 6.788L1.155 7.062L1.288 7.328L1.44 7.586\" fill=\"none\" stroke=\"#fc8f1b\" stroke-width=\"0.846\" stroke-linecap=\"round\" stroke-linejoin=\"round\"/></svg>"), format: "svg", height: 100%))#h(0.3em)chiph.re]
    )
  ]
)

#set text(font: "New Computer Modern", size: 10pt, lang: "fr")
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
    #block(width: 100%, fill: rgb("#228b22"), inset: 10pt, below: 0.6em)[
      #align(center)[#text(size: 1.4em, weight: "bold", fill: white)[CORRECTION]]
    ]
    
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
      [#text(size: 1.5em, weight: "bold")[Loi binomiale · Grands classiques]],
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

// Corrigé (numéros sur carré ambre)
#place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
#block(width: 100%, sticky: true, above: 3.5em, below: 1em)[
  #text(fill: rgb("#fc8f1b"), weight: "bold", size: 1.15em)[#smallcaps[Le hasard au tribunal des nombres]]
  #v(-0.6em)
  #line(length: 100%, stroke: 1.2pt + rgb("#fc8f1b"))
]

#block(width: 100%, inset: 0pt, sticky: true, below: 0.3em)[
  #grid(
    columns: (auto, 1fr, auto),
    column-gutter: 0.5em,
    align: horizon,
    box(fill: rgb("#e8590c"), radius: 3pt, inset: (x: 6pt, y: 3pt))[#text(fill: white, weight: "bold")[1]],
    [#text(weight: "bold")[Arbuthnot et les naissances de garçons \[guided\]]],
    []
  )
]
#[
// <polices-du-corrige>
#set text(font: "Shantell Sans", weight: "light")
#show math.equation: set text(font: "Chiphre Math")
// </polices-du-corrige>
#block(width: 100%, fill: rgb("#f0f0f0"), inset: 10pt, radius: 4pt, above: 0.5em)[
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
  On compare ce que l'on observe à ce qu'un modèle prévoit. Si le modèle rend l'observation presque impossible, on le rejette. Il reste alors à en chercher un meilleur.
  ]
  
  #ubu-item-bloc([], w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", avant: ((numbering("1)", 1), "1)"),))[Chaque naissance donne un garçon ou une fille avec la même probabilité. Si l'on échange les mots « garçon » et « fille », le modèle ne change pas : les deux évènements ont donc *la même probabilité *#{ show math.equation: set text(weight: "bold"); math.bold($r$) };. Il reste le cas d'égalité, de probabilité positive ou nulle. Le total vaut $1$, donc $2r lt.eq.slant 1$, c'est-à-dire #{ show math.equation: set text(weight: "bold"); math.bold($r lt.eq.slant display(frac(1, 2))$) };.]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 2), w: "a)", tete: [On répète $82$ fois la même épreuve, « observer une année », de façon indépendante. Elle a deux issues : l'année est masculine (succès, de probabilité $r$) ou non. $S$ compte les succès, donc #{ show math.equation: set text(weight: "bold"); math.bold($S$) };* suit la loi *#{ show math.equation: set text(weight: "bold"); math.bold($cal(B)(82 thin ;r)$) };. L'évènement $brace.l S=82 brace.r$ demande $82$ succès :])[$ P(S=82)=r^(82) lt.eq.slant (frac(1, 2))^(82) $
  
  À la calculatrice, #{ show math.equation: set text(weight: "bold"); math.bold($(display(frac(1, 2)))^(82) approx 2","07 times 10^(-25)$) };. Avec ce modèle, ce que l'on a observé est presque impossible.]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 3), w: "a)", tete: [Chaque seconde est un succès avec la probabilité $(display(frac(1, 2)))^(82)$, et on répète $10^(18)$ fois cette épreuve, de façon indépendante. Le nombre moyen de succès est l'espérance d'une loi binomiale, $n p$ :])[$ 10^(18) times (frac(1, 2))^(82) approx 2","07 times 10^(-7) $
  
  *En moyenne, on n'obtient même pas une réussite : seulement *#{ show math.equation: set text(weight: "bold"); math.bold($0","000 thin 000 thin 2$) };* environ.* Lancer la pièce depuis le début de l'Univers ne suffirait pas.]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item-bloc([], w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", avant: ((numbering("1)", 2), "1)"),), tete: [On a $n = 82$ et la probabilité d'un succès est $display(frac(1, 2))$ :])[$ E(S)=82 times frac(1, 2)=41 $
  
  $ sigma (S)=sqrt(82 times frac(1, 2) times frac(1, 2)) approx 4","53 $
  
  L'écart est $82 - 41 = 41$, et $display(frac(41, sigma (S))) approx 9","1$. *La valeur observée est à environ *#{ show math.equation: set text(weight: "bold"); math.bold($9","1$) };* écarts types de l'espérance.*]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 2), w: "a)", tete: [La calculatrice donne :])[#table(
    columns: 2,
    align: (left, left),
    table.header([*$k$*], [*$P(S lt.eq.slant k)$*]),
    [$31$], [$0","0176$],
    [$32$], [$0","0299$],
    [$49$], [$0","9701$],
    [$50$], [$0","9824$]
  )
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  *Donc *#{ show math.equation: set text(weight: "bold"); math.bold($a = 32$) };* et *#{ show math.equation: set text(weight: "bold"); math.bold($b = 50$) }; : avec ce modèle, il y a entre $32$ et $50$ années masculines avec une probabilité d'environ $0","965$. Or $82$ est très loin de cet intervalle. *On rejette le modèle « pile ou face ».*
  ]
  
  #import "@preview/cetz:0.3.0"
  
  #block(breakable: false, width: 100%)[
  #align(center, text(weight: "bold", size: 9pt)[#"Loi de S dans le modèle « pile ou face »"])
  #align(center, cetz.canvas({
    import cetz.draw: *
    // graduations
    line((0, 0), (6.5, 0), stroke: 0.3pt + luma(215))
    line((-0.06, 0), (0, 0), stroke: 0.5pt)
    content((-0.1, 0), anchor: "east", text(size: 6.5pt)[0])
    line((0, 0.542), (6.5, 0.542), stroke: 0.3pt + luma(215))
    line((-0.06, 0.542), (0, 0.542), stroke: 0.5pt)
    content((-0.1, 0.542), anchor: "east", text(size: 6.5pt)[1])
    line((0, 1.083), (6.5, 1.083), stroke: 0.3pt + luma(215))
    line((-0.06, 1.083), (0, 1.083), stroke: 0.5pt)
    content((-0.1, 1.083), anchor: "east", text(size: 6.5pt)[2])
    line((0, 1.625), (6.5, 1.625), stroke: 0.3pt + luma(215))
    line((-0.06, 1.625), (0, 1.625), stroke: 0.5pt)
    content((-0.1, 1.625), anchor: "east", text(size: 6.5pt)[3])
    line((0, 2.167), (6.5, 2.167), stroke: 0.3pt + luma(215))
    line((-0.06, 2.167), (0, 2.167), stroke: 0.5pt)
    content((-0.1, 2.167), anchor: "east", text(size: 6.5pt)[4])
    line((0, 2.708), (6.5, 2.708), stroke: 0.3pt + luma(215))
    line((-0.06, 2.708), (0, 2.708), stroke: 0.5pt)
    content((-0.1, 2.708), anchor: "east", text(size: 6.5pt)[5])
    line((0, 3.25), (6.5, 3.25), stroke: 0.3pt + luma(215))
    line((-0.06, 3.25), (0, 3.25), stroke: 0.5pt)
    content((-0.1, 3.25), anchor: "east", text(size: 6.5pt)[6])
    line((0, 3.792), (6.5, 3.792), stroke: 0.3pt + luma(215))
    line((-0.06, 3.792), (0, 3.792), stroke: 0.5pt)
    content((-0.1, 3.792), anchor: "east", text(size: 6.5pt)[7])
    line((0, 4.333), (6.5, 4.333), stroke: 0.3pt + luma(215))
    line((-0.06, 4.333), (0, 4.333), stroke: 0.5pt)
    content((-0.1, 4.333), anchor: "east", text(size: 6.5pt)[8])
    line((0, 4.875), (6.5, 4.875), stroke: 0.3pt + luma(215))
    line((-0.06, 4.875), (0, 4.875), stroke: 0.5pt)
    content((-0.1, 4.875), anchor: "east", text(size: 6.5pt)[9])
    // barre
    rect((0.052, 0), (0.208, 0.163), fill: rgb("#2563eb"), stroke: none)
    // barre
    rect((0.312, 0), (0.468, 0.271), fill: rgb("#2563eb"), stroke: none)
    // barre
    rect((0.572, 0), (0.728, 0.433), fill: rgb("#2563eb"), stroke: none)
    // barre
    rect((0.832, 0), (0.988, 0.65), fill: rgb("#2563eb"), stroke: none)
    // barre
    rect((1.092, 0), (1.248, 1.029), fill: rgb("#2563eb"), stroke: none)
    // barre
    rect((1.352, 0), (1.508, 1.463), fill: rgb("#2563eb"), stroke: none)
    // barre
    rect((1.612, 0), (1.768, 2.004), fill: rgb("#2563eb"), stroke: none)
    // barre
    rect((1.872, 0), (2.028, 2.6), fill: rgb("#2563eb"), stroke: none)
    // barre
    rect((2.132, 0), (2.288, 3.25), fill: rgb("#2563eb"), stroke: none)
    // barre
    rect((2.392, 0), (2.548, 3.846), fill: rgb("#2563eb"), stroke: none)
    // barre
    rect((2.652, 0), (2.808, 4.333), fill: rgb("#2563eb"), stroke: none)
    // barre
    rect((2.912, 0), (3.068, 4.658), fill: rgb("#2563eb"), stroke: none)
    // barre
    rect((3.172, 0), (3.328, 4.767), fill: rgb("#2563eb"), stroke: none)
    // barre
    rect((3.432, 0), (3.588, 4.658), fill: rgb("#2563eb"), stroke: none)
    // barre
    rect((3.692, 0), (3.848, 4.333), fill: rgb("#2563eb"), stroke: none)
    // barre
    rect((3.952, 0), (4.108, 3.846), fill: rgb("#2563eb"), stroke: none)
    // barre
    rect((4.212, 0), (4.368, 3.25), fill: rgb("#2563eb"), stroke: none)
    // barre
    rect((4.472, 0), (4.628, 2.6), fill: rgb("#2563eb"), stroke: none)
    // barre
    rect((4.732, 0), (4.888, 2.004), fill: rgb("#2563eb"), stroke: none)
    // barre
    rect((4.992, 0), (5.148, 1.463), fill: rgb("#2563eb"), stroke: none)
    // barre
    rect((5.252, 0), (5.408, 1.029), fill: rgb("#2563eb"), stroke: none)
    // barre
    rect((5.512, 0), (5.668, 0.65), fill: rgb("#2563eb"), stroke: none)
    // barre
    rect((5.772, 0), (5.928, 0.433), fill: rgb("#2563eb"), stroke: none)
    // barre
    rect((6.032, 0), (6.188, 0.271), fill: rgb("#2563eb"), stroke: none)
    // barre
    rect((6.292, 0), (6.448, 0.163), fill: rgb("#2563eb"), stroke: none)
    content((0.13, -0.1), anchor: "east", angle: 45deg, text(size: 6.5pt)[#"29"])
    content((0.39, -0.1), anchor: "east", angle: 45deg, text(size: 6.5pt)[#"30"])
    content((0.65, -0.1), anchor: "east", angle: 45deg, text(size: 6.5pt)[#"31"])
    content((0.91, -0.1), anchor: "east", angle: 45deg, text(size: 6.5pt)[#"32"])
    content((1.17, -0.1), anchor: "east", angle: 45deg, text(size: 6.5pt)[#"33"])
    content((1.43, -0.1), anchor: "east", angle: 45deg, text(size: 6.5pt)[#"34"])
    content((1.69, -0.1), anchor: "east", angle: 45deg, text(size: 6.5pt)[#"35"])
    content((1.95, -0.1), anchor: "east", angle: 45deg, text(size: 6.5pt)[#"36"])
    content((2.21, -0.1), anchor: "east", angle: 45deg, text(size: 6.5pt)[#"37"])
    content((2.47, -0.1), anchor: "east", angle: 45deg, text(size: 6.5pt)[#"38"])
    content((2.73, -0.1), anchor: "east", angle: 45deg, text(size: 6.5pt)[#"39"])
    content((2.99, -0.1), anchor: "east", angle: 45deg, text(size: 6.5pt)[#"40"])
    content((3.25, -0.1), anchor: "east", angle: 45deg, text(size: 6.5pt)[#"41"])
    content((3.51, -0.1), anchor: "east", angle: 45deg, text(size: 6.5pt)[#"42"])
    content((3.77, -0.1), anchor: "east", angle: 45deg, text(size: 6.5pt)[#"43"])
    content((4.03, -0.1), anchor: "east", angle: 45deg, text(size: 6.5pt)[#"44"])
    content((4.29, -0.1), anchor: "east", angle: 45deg, text(size: 6.5pt)[#"45"])
    content((4.55, -0.1), anchor: "east", angle: 45deg, text(size: 6.5pt)[#"46"])
    content((4.81, -0.1), anchor: "east", angle: 45deg, text(size: 6.5pt)[#"47"])
    content((5.07, -0.1), anchor: "east", angle: 45deg, text(size: 6.5pt)[#"48"])
    content((5.33, -0.1), anchor: "east", angle: 45deg, text(size: 6.5pt)[#"49"])
    content((5.59, -0.1), anchor: "east", angle: 45deg, text(size: 6.5pt)[#"50"])
    content((5.85, -0.1), anchor: "east", angle: 45deg, text(size: 6.5pt)[#"51"])
    content((6.11, -0.1), anchor: "east", angle: 45deg, text(size: 6.5pt)[#"52"])
    content((6.37, -0.1), anchor: "east", angle: 45deg, text(size: 6.5pt)[#"53"])
    // axes
    line((0, 0), (6.7, 0), stroke: 0.6pt)
    line((0, 0), (0, 5.225), stroke: 0.6pt, mark: (end: ">", fill: black))
    content((0, 5.325), anchor: "south", text(size: 7pt)[#"probabilité (en %)"])
    content((3.25, -0.52), anchor: "north", text(size: 7pt)[#"nombre d'années masculines"])
  }))
  ]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 3), w: "a)", tete: [Il y a $5 thin 218+4 thin 683=9 thin 901$ naissances. On répète $9 thin 901$ fois la même épreuve, de façon indépendante, et $G$ compte les garçons : #{ show math.equation: set text(weight: "bold"); math.bold($G$) };* suit la loi *#{ show math.equation: set text(weight: "bold"); math.bold($cal(B)(9 thin 901 thin ;display(frac(1, 2)))$) };. Donc :])[$ E(G)=9 thin 901 times frac(1, 2)=4 thin 950","5 $
  
  $ sigma (G)=sqrt(9 thin 901 times frac(1, 2) times frac(1, 2)) approx 49","75 $
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  Un logiciel donne :
  ]
  
  #table(
    columns: 2,
    align: (left, left),
    table.header([*$k$*], [*$P(G lt.eq.slant k)$*]),
    [$4 thin 852$], [$0","0244$],
    [$4 thin 853$], [$0","0256$],
    [$5 thin 047$], [$0","9744$],
    [$5 thin 048$], [$0","9756$]
  )
  
  L'intervalle est $bracket.l 4 thin 853 thin semi 5 thin 048 bracket.r$, et $5 thin 218$ est dehors, à environ $5","4$ écarts types de l'espérance. *Une seule année suffit pour rejeter le modèle*, car le nombre de naissances est grand.]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item-bloc([], w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", avant: ((numbering("1)", 3), "1)"),), tete: [On répète $14 thin 000$ fois la même épreuve, « lancer le dé », de façon indépendante. Le succès est « garçon », de probabilité $display(frac(18, 35)) approx 0","514$. $X$ compte les succès : #{ show math.equation: set text(weight: "bold"); math.bold($X$) };* suit la loi *#{ show math.equation: set text(weight: "bold"); math.bold($cal(B)(14 thin 000 thin ;display(frac(18, 35)))$) };.])[$ E(X)=14 thin 000 times frac(18, 35)=7 thin 200 $
  
  $ sigma (X)=sqrt(14 thin 000 times frac(18, 35) times frac(17, 35)) approx 59","14 $
  
  On attend en moyenne $7 thin 200$ garçons et $6 thin 800$ filles par an.]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 2), w: "a)", tete: [L'année est masculine s'il naît au moins $7 thin 001$ garçons, donc :])[$ r=1-P(X lt.eq.slant 7 thin 000) approx 0","999 thin 63 $
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  Les années sont indépendantes. La probabilité que les $82$ soient masculines est :
  ]
  
  $ r^(82) approx 0","999 thin 63^(82) approx 0","97 $
  
  *Ce qui était presque impossible devient presque certain.* Il suffit d'un hasard légèrement déséquilibré : $18$ faces contre $17$.]
  #ubu-item(numbering("a)", 3), w: "a)")[*Non.* Le calcul dit seulement que la probabilité $display(frac(1, 2))$ ne convient pas. Il ne dit pas par quoi la remplacer. Le dé à $35$ faces explique aussi les observations, avec le hasard seul.]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item-bloc([], w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", avant: ((numbering("1)", 4), "1)"),), tete: [$Y$ suit la loi $cal(B)(20 thin ;0","512)$. Il naît plus de garçons si $Y gt.eq.slant 11$, autant si $Y = 10$, plus de filles si $Y lt.eq.slant 9$. La calculatrice donne :])[#table(
    columns: 2,
    align: (left, left),
    table.header([*Évènement*], [*Probabilité*]),
    [$brace.l Y gt.eq.slant 11 brace.r$], [$0","455$],
    [$brace.l Y=10 brace.r$], [$0","175$],
    [$brace.l Y lt.eq.slant 9 brace.r$], [$0","370$]
  )
  
  *Les garçons sont majoritaires moins d'une semaine sur deux*, alors que chaque naissance donne plus souvent un garçon. Les semaines d'égalité et les semaines à majorité de filles sont fréquentes.]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 2), w: "a)", tete: [Il naît plus de garçons que de filles quand le nombre $k$ de garçons dépasse la moitié de $n$. La boucle commence donc à `n // 2 + 1`, et la fonction renvoie la somme `s` :])[#ubu-code(```
  from math import comb
  
  def majorite(n, p):
      s = 0
      for k in range(n // 2 + 1, n + 1):
          c = comb(n, k)
          s = s + c * p**k * (1 - p)**(n - k)
      return s
  
  print(majorite(20, 0.512))
  print(majorite(200, 0.512))
  ```)
  
  *Le programme donne environ *#{ show math.equation: set text(weight: "bold"); math.bold($0","455$) };* pour *#{ show math.equation: set text(weight: "bold"); math.bold($20$) };* naissances et *#{ show math.equation: set text(weight: "bold"); math.bold($0","606$) };* pour *#{ show math.equation: set text(weight: "bold"); math.bold($200$) };*.*]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 3), w: "a)", tete: [On obtient :])[#table(
    columns: 2,
    align: (left, left),
    table.header([*$n$*], [*Plus de garçons que de filles*]),
    [$20$], [$0","455$],
    [$200$], [$0","606$],
    [$2 thin 000$], [$0","853$],
    [$14 thin 000$], [$0","998$]
  )
  
  La proportion $0","512$ ne dépasse $0","5$ que de $1","2$ point de pourcentage. *Un si petit déséquilibre ne se voit que sur de grands effectifs.* À l'échelle d'une grande ville, il se voit presque chaque année. À l'échelle d'une maternité, le hasard le cache.]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 5), w: "1)", tete: [Pour une proportion de garçons $0","512$, la proportion de filles est $0","488$ :])[$ frac(0","512, 0","488) approx 1","049 $
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  À Londres :
  ]
  
  $ frac(484 thin 382, 453 thin 841) approx 1","067 $
  
  *Il naît aujourd'hui environ *#{ show math.equation: set text(weight: "bold"); math.bold($105$) };* garçons pour *#{ show math.equation: set text(weight: "bold"); math.bold($100$) };* filles. À Londres, on en comptait environ *#{ show math.equation: set text(weight: "bold"); math.bold($107$) };* pour *#{ show math.equation: set text(weight: "bold"); math.bold($100$) };*.*]
]
]


#place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
#block(width: 100%, inset: 0pt, sticky: true, below: 0.3em)[
  #grid(
    columns: (auto, 1fr, auto),
    column-gutter: 0.5em,
    align: horizon,
    box(fill: rgb("#e8590c"), radius: 3pt, inset: (x: 6pt, y: 3pt))[#text(fill: white, weight: "bold")[2]],
    [#text(weight: "bold")[Arbuthnot et les naissances de garçons \[autonomous\]]],
    []
  )
]
#[
// <polices-du-corrige>
#set text(font: "Shantell Sans", weight: "light")
#show math.equation: set text(font: "Chiphre Math")
// </polices-du-corrige>
#block(width: 100%, fill: rgb("#f0f0f0"), inset: 10pt, radius: 4pt, above: 0.5em)[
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
  On compare ce que l'on observe à ce qu'un modèle prévoit. Si le modèle rend l'observation presque impossible, on le rejette. Il reste alors à en chercher un meilleur.
  ]
  
  #ubu-item(numbering("1)", 1), w: "1)")[Dans ce modèle, les garçons et les filles jouent le même rôle. Donc « plus de garçons que de filles » et « plus de filles que de garçons » ont la même probabilité $r$. Il reste le cas d'égalité, de probabilité positive ou nulle. Le total vaut $1$, donc $2r lt.eq.slant 1$ : #{ show math.equation: set text(weight: "bold"); math.bold($r lt.eq.slant display(frac(1, 2))$) };.
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  Les $82$ années sont indépendantes, donc la probabilité qu'elles soient toutes masculines est :
  ]
  
  $ r^(82) lt.eq.slant (frac(1, 2))^(82) approx 2","07 times 10^(-25) $
  
  *Cette probabilité est inférieure à *#{ show math.equation: set text(weight: "bold"); math.bold($10^(-24)$) };*.* Avec ce modèle, ce que l'on a observé est presque impossible.]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item-bloc([], w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", avant: ((numbering("1)", 2), "1)"),), tete: [On répète $82$ fois la même épreuve, « observer une année », de façon indépendante. Elle a deux issues : l'année est masculine (succès, de probabilité $display(frac(1, 2))$) ou non. $S$ compte les succès : $S$ suit la loi $cal(B)(82 thin ;display(frac(1, 2)))$. La calculatrice donne :])[#table(
    columns: 2,
    align: (left, left),
    table.header([*$k$*], [*$P(S lt.eq.slant k)$*]),
    [$31$], [$0","0176$],
    [$32$], [$0","0299$],
    [$49$], [$0","9701$],
    [$50$], [$0","9824$]
  )
  
  Donc $a = 32$ et $b = 50$. La valeur observée, $82$, est hors de $bracket.l 32 thin semi 50 bracket.r$ : *on rejette le modèle*.
  
  On peut aussi compter l'écart en écarts types. On a $E(S)=41$ et $sigma (S)=sqrt(82 times display(frac(1, 4))) approx 4","53$. L'écart $82 - 41 = 41$ vaut environ $9","1$ écarts types : c'est énorme.]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 2), w: "a)", tete: [Il y a $5 thin 218+4 thin 683=9 thin 901$ naissances. $G$ compte les garçons parmi $9 thin 901$ naissances identiques et indépendantes : $G$ suit la loi $cal(B)(9 thin 901 thin ;display(frac(1, 2)))$. Un logiciel donne :])[#table(
    columns: 2,
    align: (left, left),
    table.header([*$k$*], [*$P(G lt.eq.slant k)$*]),
    [$4 thin 852$], [$0","0244$],
    [$4 thin 853$], [$0","0256$],
    [$5 thin 047$], [$0","9744$],
    [$5 thin 048$], [$0","9756$]
  )
  
  L'intervalle est $bracket.l 4 thin 853 thin semi 5 thin 048 bracket.r$, et $5 thin 218$ est dehors. *Une seule année suffit pour rejeter le modèle*, car le nombre de naissances est grand. L'écart à l'espérance, $5 thin 218-4 thin 950","5=267","5$, vaut environ $5","4$ écarts types.]
  #ubu-item(numbering("a)", 3), w: "a)")[*Les calculs disent seulement que la probabilité *#{ show math.equation: set text(weight: "bold"); math.bold($display(frac(1, 2))$) };* ne convient pas.* Ils ne disent pas par quoi la remplacer, et ne prouvent donc pas la conclusion d'Arbuthnot.]]
  #ubu-item(numbering("1)", 3), w: "1)")[On répète $14 thin 000$ fois la même épreuve, « lancer le dé », de façon indépendante. Le succès est « garçon », de probabilité $display(frac(18, 35)) approx 0","514$. $X$ compte les succès : #{ show math.equation: set text(weight: "bold"); math.bold($X$) };* suit la loi *#{ show math.equation: set text(weight: "bold"); math.bold($cal(B)(14 thin 000 thin ;display(frac(18, 35)))$) };.
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  Une année est masculine s'il naît au moins $7 thin 001$ garçons. Avec ce modèle :
  ]
  
  $ r=1-P(X lt.eq.slant 7 thin 000) approx 0","999 thin 63 $
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  Les années sont indépendantes. La probabilité que les $82$ soient masculines est :
  ]
  
  $ r^(82) approx 0","999 thin 63^(82) approx 0","97 $
  
  *Ce qui était presque impossible devient presque certain.* Le hasard suffit pour expliquer les observations, s'il est légèrement déséquilibré : $18$ faces contre $17$.]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 4), w: "1)", tete: [$Y$ compte les garçons parmi $n$ naissances identiques et indépendantes : $Y$ suit la loi $cal(B)(n thin ;0","512)$. Il naît plus de garçons que de filles si $Y gt.eq.slant 11$ pour $n = 20$, et si $Y gt.eq.slant 101$ pour $n = 200$. La calculatrice donne les deux premières lignes :])[#table(
    columns: 2,
    align: (left, left),
    table.header([*$n$*], [*Plus de garçons que de filles*]),
    [$20$], [$0","455$],
    [$200$], [$0","606$],
    [$2 thin 000$], [$0","853$],
    [$14 thin 000$], [$0","998$]
  )
  
  *Avec *#{ show math.equation: set text(weight: "bold"); math.bold($20$) };* naissances, les garçons sont majoritaires moins d'une semaine sur deux.* Les autres semaines, il y a égalité (probabilité $0","175$) ou plus de filles (probabilité $0","370$). La proportion $0","512$ ne dépasse $0","5$ que de $1","2$ point de pourcentage : un si petit déséquilibre ne se voit que sur de grands effectifs.]
]
]


#place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
#block(width: 100%, inset: 0pt, sticky: true, below: 0.3em)[
  #grid(
    columns: (auto, 1fr, auto),
    column-gutter: 0.5em,
    align: horizon,
    box(fill: rgb("#e8590c"), radius: 3pt, inset: (x: 6pt, y: 3pt))[#text(fill: white, weight: "bold")[3]],
    [#text(weight: "bold")[Un jury tiré au hasard ? L'affaire Castaneda \[guided\]]],
    []
  )
]
#[
// <polices-du-corrige>
#set text(font: "Shantell Sans", weight: "light")
#show math.equation: set text(font: "Chiphre Math")
// </polices-du-corrige>
#block(width: 100%, fill: rgb("#f0f0f0"), inset: 10pt, radius: 4pt, above: 0.5em)[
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
  On fait comme si les personnes avaient été tirées au sort, et on regarde si la valeur observée fait partie des résultats habituels d'un tel tirage.
  ]
  
  #ubu-item-bloc([], w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", avant: ((numbering("1)", 1), "1)"),))[On répète $870$ fois la même épreuve, « choisir une personne au hasard ». Elle a deux issues : la personne est d'origine mexicaine (succès, de probabilité $0","791$) ou non. Les habitants sont si nombreux que retirer quelques personnes ne change presque pas les proportions. On fait donc comme si les tirages étaient identiques et indépendants (tirage avec remise). $X$ compte les succès : #{ show math.equation: set text(weight: "bold"); math.bold($X$) };* suit la loi *#{ show math.equation: set text(weight: "bold"); math.bold($cal(B)(870 thin ;0","791)$) };.]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 2), w: "a)", tete: [On calcule :])[$ E(X)=870 times 0","791=688","17 $
  
  $ sigma (X)=sqrt(870 times 0","791 times 0","209) approx 11","99 $
  
  *Si l'on tirait au sort de nombreux groupes de *#{ show math.equation: set text(weight: "bold"); math.bold($870$) };* personnes, on y compterait en moyenne environ *#{ show math.equation: set text(weight: "bold"); math.bold($688$) };* personnes d'origine mexicaine.*]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 3), w: "a)", tete: [La fréquence observée est $display(frac(339, 870)) approx 0","390$, soit environ $39$ %, au lieu de $79","1$ %. L'écart à l'espérance est $688","17 - 339 = 349","17$, et :])[$ frac(349","17, sigma (X)) approx 29","1 $
  
  *La valeur *#{ show math.equation: set text(weight: "bold"); math.bold($339$) };* est à environ *#{ show math.equation: set text(weight: "bold"); math.bold($29","1$) };* écarts types au-dessous de l'espérance.* C'est un écart énorme.]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item-bloc([], w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", avant: ((numbering("1)", 2), "1)"),), tete: [La calculatrice donne :])[#table(
    columns: 2,
    align: (left, left),
    table.header([*$k$*], [*$P(X lt.eq.slant k)$*]),
    [$663$], [$0","0210$],
    [$664$], [$0","0255$],
    [$710$], [$0","9702$],
    [$711$], [$0","9756$]
  )
  
  Donc $a = 664$ et $b = 711$ : un tirage au sort donne entre $664$ et $711$ personnes d'origine mexicaine avec une probabilité d'environ $0","955$. Or $339$ est hors de cet intervalle. *On rejette le modèle du tirage au sort.*]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 2), w: "a)", tete: [Avec les nouvelles valeurs, on lit :])[#table(
    columns: 2,
    align: (left, left),
    table.header([*$k$*], [*$P(X lt.eq.slant k)$*]),
    [$647$], [$0","000 thin 46$],
    [$648$], [$0","000 thin 61$],
    [$726$], [$0","999 thin 48$],
    [$727$], [$0","999 thin 62$]
  )
  
  L'intervalle est $bracket.l 648 thin semi 727 bracket.r$. Il est un peu plus large, mais $339$ reste très loin. *La décision est la même*, avec un risque d'erreur bien plus petit.]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item-bloc([], w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", avant: ((numbering("1)", 3), "1)"),), tete: [*Non.* L'évènement $brace.l X=0 brace.r$ est contenu dans $brace.l X lt.eq.slant 339 brace.r$, et sa probabilité n'est pas nulle :])[$ P(X=0)=0","209^(870)>0 $
  
  Donc $P(X lt.eq.slant 339)>0$. La calculatrice affiche $0$ parce que ce nombre est trop petit pour elle.]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 2), w: "a)", tete: [On a $0","791=display(frac(791, 1000))$ et $0","209=display(frac(209, 1000))$. La formule de la loi binomiale donne, pour tout $k$ de $0$ à $870$ :])[$ P(X=k)=binom(870, k)frac(791^k times 209^(870-k), 1000^(870)) $
  
  En effet, les deux puissances de $1000$ ont pour exposants $k$ et $870 - k$, de somme $870$. La boucle ajoute les numérateurs pour $k$ allant de $0$ à $339$. *On obtient donc *#{ show math.equation: set text(weight: "bold"); math.bold($P(X lt.eq.slant 339)=display(frac(N, 1000^(870)))$) };*.*]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 3), w: "a)", tete: [La boucle `while` augmente $m$ tant que $N times 10^(m+1) lt.eq.slant 1000^(870)$. *Le programme affiche donc le plus grand entier *#{ show math.equation: set text(weight: "bold"); math.bold($m$) };* tel que *#{ show math.equation: set text(weight: "bold"); math.bold($N times 10^m lt.eq.slant 1000^(870)$) };*.* On divise cette inégalité par $1000^(870) times 10^m$ :])[$ frac(N, 1000^(870)) lt.eq.slant frac(1, 10^m) $
  
  Pour $m = 144$, on obtient #{ show math.equation: set text(weight: "bold"); math.bold($P(X lt.eq.slant 339) lt.eq.slant 10^(-144)$) };. Or $10^(-144)<10^(-140)$ : *ce que la Cour a écrit est exact*. L'évènement n'est pas impossible, mais on ne s'attend pas à l'observer un jour.]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item-bloc([], w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", avant: ((numbering("1)", 4), "1)"),), tete: [On a $E(Y)=12 times 0","791=9","492$ : un jury tiré au sort compte en moyenne environ $9","5$ personnes d'origine mexicaine. La calculatrice donne :])[#table(
    columns: 2,
    align: (left, left),
    table.header([*$k$*], [*$P(Y lt.eq.slant k)$*]),
    [$6$], [$0","0239$],
    [$7$], [$0","0851$],
    [$11$], [$0","940$],
    [$12$], [$1$]
  )
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  *L'intervalle est *#{ show math.equation: set text(weight: "bold"); math.bold($bracket.l 7 thin semi 12 bracket.r$) };*.*
  ]
  
  #import "@preview/cetz:0.3.0"
  
  #block(breakable: false, width: 100%)[
  #align(center, text(weight: "bold", size: 9pt)[#"Loi de Y pour un jury de 12 personnes"])
  #align(center, cetz.canvas({
    import cetz.draw: *
    // graduations
    line((0, 0), (6.5, 0), stroke: 0.3pt + luma(215))
    line((-0.06, 0), (0, 0), stroke: 0.5pt)
    content((-0.1, 0), anchor: "east", text(size: 6.5pt)[0])
    line((0, 0.813), (6.5, 0.813), stroke: 0.3pt + luma(215))
    line((-0.06, 0.813), (0, 0.813), stroke: 0.5pt)
    content((-0.1, 0.813), anchor: "east", text(size: 6.5pt)[5])
    line((0, 1.625), (6.5, 1.625), stroke: 0.3pt + luma(215))
    line((-0.06, 1.625), (0, 1.625), stroke: 0.5pt)
    content((-0.1, 1.625), anchor: "east", text(size: 6.5pt)[10])
    line((0, 2.438), (6.5, 2.438), stroke: 0.3pt + luma(215))
    line((-0.06, 2.438), (0, 2.438), stroke: 0.5pt)
    content((-0.1, 2.438), anchor: "east", text(size: 6.5pt)[15])
    line((0, 3.25), (6.5, 3.25), stroke: 0.3pt + luma(215))
    line((-0.06, 3.25), (0, 3.25), stroke: 0.5pt)
    content((-0.1, 3.25), anchor: "east", text(size: 6.5pt)[20])
    line((0, 4.063), (6.5, 4.063), stroke: 0.3pt + luma(215))
    line((-0.06, 4.063), (0, 4.063), stroke: 0.5pt)
    content((-0.1, 4.063), anchor: "east", text(size: 6.5pt)[25])
    line((0, 4.875), (6.5, 4.875), stroke: 0.3pt + luma(215))
    line((-0.06, 4.875), (0, 4.875), stroke: 0.5pt)
    content((-0.1, 4.875), anchor: "east", text(size: 6.5pt)[30])
    // barre
    rect((0.144, 0), (0.578, 0.016), fill: rgb("#2563eb"), stroke: none)
    content((0.361, 0.076), anchor: "south", text(size: 6.5pt)[#"0,1 %"])
    // barre
    rect((0.867, 0), (1.3, 0.065), fill: rgb("#2563eb"), stroke: none)
    content((1.083, 0.125), anchor: "south", text(size: 6.5pt)[#"0,4 %"])
    // barre
    rect((1.589, 0), (2.022, 0.309), fill: rgb("#2563eb"), stroke: none)
    content((1.806, 0.369), anchor: "south", text(size: 6.5pt)[#"1,9 %"])
    // barre
    rect((2.311, 0), (2.744, 0.991), fill: rgb("#2563eb"), stroke: none)
    content((2.528, 1.051), anchor: "south", text(size: 6.5pt)[#"6,1 %"])
    // barre
    rect((3.033, 0), (3.467, 2.356), fill: rgb("#2563eb"), stroke: none)
    content((3.25, 2.416), anchor: "south", text(size: 6.5pt)[#"14,5 %"])
    // barre
    rect((3.756, 0), (4.189, 3.949), fill: rgb("#2563eb"), stroke: none)
    content((3.972, 4.009), anchor: "south", text(size: 6.5pt)[#"24,3 %"])
    // barre
    rect((4.478, 0), (4.911, 4.485), fill: rgb("#2563eb"), stroke: none)
    content((4.694, 4.545), anchor: "south", text(size: 6.5pt)[#"27,6 %"])
    // barre
    rect((5.2, 0), (5.633, 3.087), fill: rgb("#2563eb"), stroke: none)
    content((5.417, 3.147), anchor: "south", text(size: 6.5pt)[#"19 %"])
    // barre
    rect((5.922, 0), (6.356, 0.975), fill: rgb("#2563eb"), stroke: none)
    content((6.139, 1.035), anchor: "south", text(size: 6.5pt)[#"6 %"])
    content((0.361, -0.1), anchor: "east", angle: 45deg, text(size: 6.5pt)[#"4"])
    content((1.083, -0.1), anchor: "east", angle: 45deg, text(size: 6.5pt)[#"5"])
    content((1.806, -0.1), anchor: "east", angle: 45deg, text(size: 6.5pt)[#"6"])
    content((2.528, -0.1), anchor: "east", angle: 45deg, text(size: 6.5pt)[#"7"])
    content((3.25, -0.1), anchor: "east", angle: 45deg, text(size: 6.5pt)[#"8"])
    content((3.972, -0.1), anchor: "east", angle: 45deg, text(size: 6.5pt)[#"9"])
    content((4.694, -0.1), anchor: "east", angle: 45deg, text(size: 6.5pt)[#"10"])
    content((5.417, -0.1), anchor: "east", angle: 45deg, text(size: 6.5pt)[#"11"])
    content((6.139, -0.1), anchor: "east", angle: 45deg, text(size: 6.5pt)[#"12"])
    // axes
    line((0, 0), (6.7, 0), stroke: 0.6pt)
    line((0, 0), (0, 5.225), stroke: 0.6pt, mark: (end: ">", fill: black))
    content((0, 5.325), anchor: "south", text(size: 7pt)[#"probabilité (en %)"])
    content((3.25, -0.52), anchor: "north", text(size: 7pt)[#"personnes d'origine mexicaine"])
  }))
  ]]
  #ubu-item(numbering("a)", 2), w: "a)")[Le nombre $7$ est dans l'intervalle : *avec *#{ show math.equation: set text(weight: "bold"); math.bold($7$) };* personnes sur *#{ show math.equation: set text(weight: "bold"); math.bold($12$) };*, on ne rejette pas le modèle*. Pourtant, $7$ sur $12$ ne fait qu'environ $58$ %, loin de $79","1$ %. Le nombre $5$ est hors de l'intervalle : *avec *#{ show math.equation: set text(weight: "bold"); math.bold($5$) };* personnes sur *#{ show math.equation: set text(weight: "bold"); math.bold($12$) };*, on rejette le modèle*. En effet, $P(Y lt.eq.slant 5) approx 0","0051$ : cela arrive environ une fois sur $200$.]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 3), w: "a)", tete: [Les personnes sont choisies au hasard, donc on utilise les lois $cal(B)(5 thin ;0","791)$, $cal(B)(10 thin ;0","791)$ et $cal(B)(20 thin ;0","791)$. La calculatrice donne :])[#table(
    columns: 2,
    align: (left, left),
    table.header([*Au plus*], [*Probabilité*]),
    [$2$ sur $5$], [$0","065$],
    [$4$ sur $10$], [$0","0080$],
    [$8$ sur $20$], [$0","000 thin 16$]
  )
  
  *Un même pourcentage est de plus en plus surprenant quand le nombre de personnes augmente.* Avec $870$ personnes, une proportion de $39$ % ne peut plus s'expliquer par le hasard du tirage.]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item-bloc([], w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", avant: ((numbering("1)", 5), "1)"),), tete: [Pour $p = 0","65$ :])[$ E(X)=870 times 0","65=565","5 $
  
  $ sigma (X)=sqrt(870 times 0","65 times 0","35) approx 14","07 $
  
  L'écart est $565","5 - 339 = 226","5$, soit environ $16","1$ écarts types : *la valeur *#{ show math.equation: set text(weight: "bold"); math.bold($339$) };* reste très loin de ce que donne le hasard*.
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  Pour $p = 0","5$, on a $E(X)=435$ et $sigma (X) approx 14","75$. Le logiciel donne :
  ]
  
  #table(
    columns: 2,
    align: (left, left),
    table.header([*$k$*], [*$P(X lt.eq.slant k)$*]),
    [$405$], [$0","0227$],
    [$406$], [$0","0266$],
    [$463$], [$0","9734$],
    [$464$], [$0","9773$]
  )
  
  L'intervalle est $bracket.l 406 thin semi 464 bracket.r$, et $339$ est dehors : *on rejette encore le modèle*.]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 2), w: "a)", tete: [Le logiciel donne :])[#table(
    columns: 3,
    align: (left, left, left),
    table.header([**], [*$p=0","42$*], [*$p=0","43$*]),
    [$a$], [$337$], [$346$],
    [$b$], [$394$], [$403$],
    [$P(X lt.eq.slant a-1)$], [$0","0232$], [$0","0248$],
    [$P(X lt.eq.slant a)$], [$0","0273$], [$0","0291$],
    [$P(X lt.eq.slant b-1)$], [$0","9729$], [$0","9739$],
    [$P(X lt.eq.slant b)$], [$0","9769$], [$0","9777$]
  )
  
  Le nombre $339$ est dans $bracket.l 337 thin semi 394 bracket.r$, mais pas dans $bracket.l 346 thin semi 403 bracket.r$. Quand $p$ augmente encore, l'intervalle se déplace vers les grands nombres et s'éloigne de $339$. *La plus grande valeur, au centième, est *#{ show math.equation: set text(weight: "bold"); math.bold($p = 0","42$) };*.* Pour que le hasard explique la valeur $339$, il faudrait donc que les personnes d'origine mexicaine soient au plus $42$ % environ des personnes éligibles, alors qu'elles sont $79","1$ % des habitants.]
  #ubu-item(numbering("a)", 3), w: "a)")[*Les calculs écartent un tirage au hasard dans la population*, et même un tirage parmi les personnes éligibles si leur proportion $p$ dépasse $0","42$ environ. *Ils ne disent ni pourquoi l'écart existe, ni qui en est responsable, ni avec quelle intention.* La Cour a jugé que c'était à l'État d'expliquer cet écart.]]
]
]


#place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
#block(width: 100%, inset: 0pt, sticky: true, below: 0.3em)[
  #grid(
    columns: (auto, 1fr, auto),
    column-gutter: 0.5em,
    align: horizon,
    box(fill: rgb("#e8590c"), radius: 3pt, inset: (x: 6pt, y: 3pt))[#text(fill: white, weight: "bold")[4]],
    [#text(weight: "bold")[Un jury tiré au hasard ? L'affaire Castaneda \[autonomous\]]],
    []
  )
]
#[
// <polices-du-corrige>
#set text(font: "Shantell Sans", weight: "light")
#show math.equation: set text(font: "Chiphre Math")
// </polices-du-corrige>
#block(width: 100%, fill: rgb("#f0f0f0"), inset: 10pt, radius: 4pt, above: 0.5em)[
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
  On fait comme si les personnes avaient été tirées au sort, et on regarde si la valeur observée fait partie des résultats habituels d'un tel tirage.
  ]
  
  #ubu-item(numbering("1)", 1), w: "1)", tete: [On répète $870$ fois la même épreuve, « choisir une personne au hasard ». Elle a deux issues : la personne est d'origine mexicaine (succès, de probabilité $0","791$) ou non. Les habitants sont si nombreux que retirer quelques personnes ne change presque pas les proportions. On fait donc comme si les tirages étaient identiques et indépendants. $X$ compte les succès : #{ show math.equation: set text(weight: "bold"); math.bold($X$) };* suit la loi *#{ show math.equation: set text(weight: "bold"); math.bold($cal(B)(870 thin ;0","791)$) };.])[$ E(X)=870 times 0","791=688","17 $
  
  $ sigma (X)=sqrt(870 times 0","791 times 0","209) approx 11","99 $
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  On attend en moyenne environ $688$ personnes d'origine mexicaine. L'écart est $688","17 - 339 = 349","17$, et :
  ]
  
  $ frac(349","17, sigma (X)) approx 29","1 $
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  *La valeur *#{ show math.equation: set text(weight: "bold"); math.bold($339$) };* est à environ *#{ show math.equation: set text(weight: "bold"); math.bold($29","1$) };* écarts types au-dessous de l'espérance.* La calculatrice donne :
  ]
  
  #table(
    columns: 2,
    align: (left, left),
    table.header([*$k$*], [*$P(X lt.eq.slant k)$*]),
    [$663$], [$0","0210$],
    [$664$], [$0","0255$],
    [$710$], [$0","9702$],
    [$711$], [$0","9756$]
  )
  
  L'intervalle est $bracket.l 664 thin semi 711 bracket.r$, et $339$ est dehors. *On rejette le modèle du tirage au sort.*]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 2), w: "1)", tete: [Soit $Y$ le nombre de personnes d'origine mexicaine dans un jury de $12$ personnes choisies au hasard. Pour les mêmes raisons, $Y$ suit la loi $cal(B)(12 thin ;0","791)$. La calculatrice donne :])[#table(
    columns: 2,
    align: (left, left),
    table.header([*$k$*], [*$P(Y lt.eq.slant k)$*]),
    [$6$], [$0","0239$],
    [$7$], [$0","0851$],
    [$11$], [$0","940$],
    [$12$], [$1$]
  )
  
  L'intervalle est $bracket.l 7 thin semi 12 bracket.r$. *On rejette le modèle si le jury compte au plus *#{ show math.equation: set text(weight: "bold"); math.bold($6$) };* personnes d'origine mexicaine.* On ne le rejette pas si elles sont $7$ sur $12$, même si $58$ % semble loin de $79","1$ %.
  
  Sur $870$ personnes, une proportion de $58$ % représente environ $505$ personnes. Or $505$ est hors de $bracket.l 664 thin semi 711 bracket.r$ : *on rejetterait le modèle*. Un même pourcentage est donc beaucoup plus surprenant sur un grand nombre de personnes que sur un petit.]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 3), w: "1)", tete: [Le logiciel donne :])[#table(
    columns: 4,
    align: (left, left, left, left),
    table.header([**], [*$p=0","5$*], [*$p=0","43$*], [*$p=0","42$*]),
    [$a$], [$406$], [$346$], [$337$],
    [$b$], [$464$], [$403$], [$394$],
    [$P(X lt.eq.slant a-1)$], [$0","0227$], [$0","0248$], [$0","0232$],
    [$P(X lt.eq.slant a)$], [$0","0266$], [$0","0291$], [$0","0273$],
    [$P(X lt.eq.slant b-1)$], [$0","9734$], [$0","9739$], [$0","9729$],
    [$P(X lt.eq.slant b)$], [$0","9773$], [$0","9777$], [$0","9769$]
  )
  
  Le nombre $339$ est hors de $bracket.l 406 thin semi 464 bracket.r$ et de $bracket.l 346 thin semi 403 bracket.r$ : on rejette le modèle pour $p = 0","5$ et pour $p = 0","43$. Il est dans $bracket.l 337 thin semi 394 bracket.r$ : on ne le rejette pas pour $p = 0","42$. Quand $p$ augmente, l'intervalle se déplace vers les grands nombres et s'éloigne de $339$.
  
  *La plus grande valeur, au centième, est *#{ show math.equation: set text(weight: "bold"); math.bold($p = 0","42$) };*.* Pour que le hasard explique la valeur $339$, il faudrait donc que les personnes d'origine mexicaine soient au plus $42$ % environ des personnes éligibles, alors qu'elles sont $79","1$ % des habitants.]
  #ubu-item(numbering("1)", 4), w: "1)")[*Les calculs écartent un tirage au hasard dans la population*, et même un tirage parmi les personnes éligibles si leur proportion $p$ dépasse $0","42$ environ. *Ils ne disent ni pourquoi l'écart existe, ni qui en est responsable, ni avec quelle intention.* La Cour a jugé que c'était à l'État d'expliquer cet écart.]
]
]


#place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
#block(width: 100%, sticky: true, above: 3.5em, below: 1em)[
  #text(fill: rgb("#fc8f1b"), weight: "bold", size: 1.15em)[#smallcaps[Un modèle à l'épreuve]]
  #v(-0.6em)
  #line(length: 100%, stroke: 1.2pt + rgb("#fc8f1b"))
]

#block(width: 100%, inset: 0pt, sticky: true, below: 0.3em)[
  #grid(
    columns: (auto, 1fr, auto),
    column-gutter: 0.5em,
    align: horizon,
    box(fill: rgb("#e8590c"), radius: 3pt, inset: (x: 6pt, y: 3pt))[#text(fill: white, weight: "bold")[5]],
    [#text(weight: "bold")[Mendel et ses petits pois \[guided\]]],
    []
  )
]
#[
// <polices-du-corrige>
#set text(font: "Shantell Sans", weight: "light")
#show math.equation: set text(font: "Chiphre Math")
// </polices-du-corrige>
#block(width: 100%, fill: rgb("#f0f0f0"), inset: 10pt, radius: 4pt, above: 0.5em)[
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
  Un modèle simple, avec deux facteurs tirés au hasard, prévoit une proportion de graines ridées. On la confronte aux récoltes, sans oublier qu'un modèle non rejeté n'est pas un modèle prouvé.
  ]
  
  #ubu-item-bloc([], w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", avant: ((numbering("1)", 1), "1)"),), tete: [On note sur l'arbre le facteur reçu du premier parent, puis celui reçu du second.])[#import "@preview/cetz:0.3.0"
  
  #layout(size => {
  let tree = cetz.canvas({
    import cetz.draw: *
  
    // Styles
    set-style(
      content: (padding: 0.1),
      stroke: black
    )
  
    line((0.8, -3), (3, -1.5))
    content((1.76, -2.04), text(size: 0.8em)[$1/2$])
    content((3.4, -1.5), $R$)
    line((3.8, -1.5), (6, -0.75))
    content((4.82, -0.89), text(size: 0.8em)[$1/2$])
    content((6.550000000000001, -0.75), $R$)
    line((3.8, -1.5), (6, -2.25))
    content((4.98, -1.64), text(size: 0.8em)[$1/2$])
    content((6.550000000000001, -2.25), $r$)
    line((0.8, -3), (3, -4.5))
    content((2.04, -3.54), text(size: 0.8em)[$1/2$])
    content((3.4, -4.5), $r$)
    line((3.8, -4.5), (6, -3.75))
    content((4.82, -3.89), text(size: 0.8em)[$1/2$])
    content((6.550000000000001, -3.75), $R$)
    line((3.8, -4.5), (6, -5.25))
    content((4.98, -4.64), text(size: 0.8em)[$1/2$])
    content((6.550000000000001, -5.25), $r$)
  })
  let k = calc.min(1, size.width / measure(tree).width) * 100%
  scale(x: k, y: k, origin: top + left, reflow: true, tree)
  })
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  La graine est ridée seulement si elle reçoit $"r"$ deux fois :
  ]
  
  $ frac(1, 2) times frac(1, 2)=frac(1, 4) $
  
  *Une graine est ridée avec la probabilité *#{ show math.equation: set text(weight: "bold"); math.bold($display(frac(1, 4))$) };, et ronde avec la probabilité $display(frac(3, 4))$. Le modèle explique pourquoi les graines ridées réapparaissent : le facteur $"r"$ était présent, mais il ne se voyait pas.]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 2), w: "a)", tete: [Une graine ronde et pure a reçu $"R"$ deux fois, avec la probabilité $display(frac(1, 4))$. La probabilité qu'elle soit pure, sachant qu'elle est ronde, est donc :])[$ frac(1, 4) div frac(3, 4)=frac(1, 3) $
  
  *Une graine ronde sur trois, en moyenne, est pure.* Les deux autres sont hybrides.]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item-bloc([], w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", avant: ((numbering("1)", 2), "1)"),), tete: [On répète $7 thin 324$ fois la même épreuve, « observer une graine », de façon indépendante. Elle a deux issues : la graine est ridée (succès, de probabilité $display(frac(1, 4))$) ou non. $X$ compte les succès : #{ show math.equation: set text(weight: "bold"); math.bold($X$) };* suit la loi *#{ show math.equation: set text(weight: "bold"); math.bold($cal(B)(7 thin 324 thin ;display(frac(1, 4)))$) };.])[$ E(X)=7 thin 324 times frac(1, 4)=1 thin 831 $
  
  $ sigma (X)=sqrt(7 thin 324 times frac(1, 4) times frac(3, 4)) approx 37","06 $
  
  On attend en moyenne $1 thin 831$ graines ridées. Mendel en a compté $19$ de plus, soit un écart d'environ un demi-écart type.]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 2), w: "a)", tete: [Le logiciel donne :])[#table(
    columns: 2,
    align: (left, left),
    table.header([*$k$*], [*$P(X lt.eq.slant k)$*]),
    [$1 thin 758$], [$0","0248$],
    [$1 thin 759$], [$0","0265$],
    [$1 thin 903$], [$0","9744$],
    [$1 thin 904$], [$0","9760$]
  )
  
  L'intervalle est $bracket.l 1 thin 759 thin semi 1 thin 904 bracket.r$, de probabilité environ $0","951$, et $1 thin 850$ est dedans. *On ne rejette pas le modèle : la récolte est compatible avec la probabilité *#{ show math.equation: set text(weight: "bold"); math.bold($display(frac(1, 4))$) };*.*]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item-bloc([], w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", avant: ((numbering("1)", 3), "1)"),), tete: [Le logiciel donne :])[#table(
    columns: 4,
    align: (left, left, left, left),
    table.header([**], [*$0","24$*], [*$0","26$*], [*$0","27$*]),
    [$a$], [$1 thin 686$], [$1 thin 831$], [$1 thin 903$],
    [$b$], [$1 thin 830$], [$1 thin 978$], [$2 thin 052$],
    [$P(X lt.eq.slant a-1)$], [$0","0236$], [$0","0244$], [$0","0239$],
    [$P(X lt.eq.slant a)$], [$0","0252$], [$0","0260$], [$0","0254$],
    [$P(X lt.eq.slant b-1)$], [$0","9748$], [$0","9742$], [$0","9740$],
    [$P(X lt.eq.slant b)$], [$0","9763$], [$0","9757$], [$0","9755$]
  )
  
  Le nombre $1 thin 850$ est hors de $bracket.l 1 thin 686 thin semi 1 thin 830 bracket.r$ et de $bracket.l 1 thin 903 thin semi 2 thin 052 bracket.r$ : on rejette $0","24$ et $0","27$. Mais il est dans $bracket.l 1 thin 831 thin semi 1 thin 978 bracket.r$ : on ne rejette pas $0","26$. *La récolte seule ne permet pas de choisir entre *#{ show math.equation: set text(weight: "bold"); math.bold($0","25$) };* et *#{ show math.equation: set text(weight: "bold"); math.bold($0","26$) };*.*]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 2), w: "a)", tete: [Il y a $6 thin 022+2 thin 001=8 thin 023$ graines, que l'on suppose indépendantes. $Z$ compte les graines vertes, donc $Z$ suit la loi $cal(B)(8 thin 023 thin ;display(frac(1, 4)))$. On a $E(Z)=2 thin 005","75$ et $sigma (Z) approx 38","79$. Le logiciel donne :])[#table(
    columns: 2,
    align: (left, left),
    table.header([*$k$*], [*$P(Z lt.eq.slant k)$*]),
    [$1 thin 929$], [$0","0243$],
    [$1 thin 930$], [$0","0258$],
    [$2 thin 081$], [$0","9742$],
    [$2 thin 082$], [$0","9757$]
  )
  
  L'intervalle est $bracket.l 1 thin 930 thin semi 2 thin 082 bracket.r$, et $2 thin 001$ est dedans : *on ne rejette pas le modèle*.
  
  Ce n'est toujours pas une preuve. Mais la valeur $display(frac(1, 4))$ n'a pas été choisie pour coller aux graines ridées : elle vient d'une explication. *Cette explication a prévu un autre résultat, et l'observation est en accord avec elle.* Rien, en revanche, n'explique la valeur $0","26$.]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item-bloc([], w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", avant: ((numbering("1)", 4), "1)"),), tete: [La plante est classée pure si ses $10$ graines donnent toutes de grandes plantes. Pour une plante hybride, les graines sont indépendantes :])[$ (frac(3, 4))^(10) approx 0","0563 $
  
  *Une plante hybride est classée pure par erreur avec une probabilité d'environ *#{ show math.equation: set text(weight: "bold"); math.bold($0","056$) };, soit plus d'une fois sur $20$.]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 2), w: "a)", tete: [Avec $m$ graines, la probabilité d'erreur est $0","75^m$. La fonction $ln$ est strictement croissante, donc :])[#align(center)[#ubu-calcul[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [$0","75^m lt.eq.slant 0","01$], [$<=>$], [$m ln(0","75) lt.eq.slant ln(0","01)$], [],
    [], [$<=>$], [$m gt.eq.slant display(frac(ln(0","01), ln(0","75)))$], []
  )]]
  
  On a divisé par $ln(0","75)$, strictement négatif car $0","75 < 1$ : le sens de l'inégalité change. Or $display(frac(ln(0","01), ln(0","75))) approx 16","008$. *Il faut semer au moins *#{ show math.equation: set text(weight: "bold"); math.bold($17$) };* graines.* Avec $16$ graines, la probabilité d'erreur est encore juste au-dessus de $1$ %, environ $0","010 thin 02$.]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 3), w: "a)", tete: [Soit $A$ l'évènement « la plante est pure » et $C$ l'évènement « la plante est classée pure ». Une plante pure est toujours classée pure. D'après la formule des probabilités totales :])[#align(center)[#ubu-calcul[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [$P(C)$], [$=$], [$P(A) times 1+P(overline(A)) times (display(frac(3, 4)))^(10)$], [],
    [], [$=$], [$display(frac(1, 3)) times 1+display(frac(2, 3)) times (display(frac(3, 4)))^(10)$], [],
    [], [], [$approx 0","3709$], []
  )]]
  
  *Une grande plante est classée pure avec une probabilité d'environ *#{ show math.equation: set text(weight: "bold"); math.bold($0","3709$) };, et non $display(frac(1, 3))$.]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item-bloc([], w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", avant: ((numbering("1)", 5), "1)"),), tete: [Certaines plantes hybrides sont classées pures par erreur. *Le nombre de plantes classées pures doit donc dépasser, en moyenne, le tiers des plantes.* On répète $600$ fois la même épreuve, « tester une plante », de façon indépendante. Le succès est « la plante est classée pure ». $Y$ compte les succès : $Y$ suit la loi $cal(B)(600 thin ;0","3709)$.])[$ E(Y)=600 times 0","3709=222","54 $
  
  $ sigma (Y)=sqrt(600 times 0","3709 times 0","6291) approx 11","83 $
  
  *Mendel aurait dû attendre en moyenne environ *#{ show math.equation: set text(weight: "bold"); math.bold($223$) };* plantes classées pures, et non *#{ show math.equation: set text(weight: "bold"); math.bold($200$) };*.*]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 2), w: "a)", tete: [Le logiciel donne :])[#table(
    columns: 2,
    align: (left, left),
    table.header([*$k$*], [*$P(Y lt.eq.slant k)$*]),
    [$198$], [$0","0205$],
    [$199$], [$0","0251$],
    [$245$], [$0","9733$],
    [$246$], [$0","9780$]
  )
  
  L'intervalle est $bracket.l 199 thin semi 246 bracket.r$. *La valeur *#{ show math.equation: set text(weight: "bold"); math.bold($201$) };* est dedans, mais de peu : on ne rejette pas le modèle.* En effet, $P(Y lt.eq.slant 201) approx 0","037$.]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 3), w: "a)", tete: [Avec la probabilité $0","3709$ :])[#align(center)[#ubu-calcul[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [], [], [$P(199 lt.eq.slant Y lt.eq.slant 201)$], [],
    [], [$=$], [$P(Y lt.eq.slant 201)-P(Y lt.eq.slant 198)$], [],
    [], [], [$approx 0","0370-0","0205$], [],
    [], [], [$approx 0","0165$], []
  )]]
  
  Avec la probabilité $display(frac(1, 3))$, on trouve environ $0","103$, soit six fois plus. *Le résultat est très proche de ce que Mendel attendait, et plutôt loin de ce qu'il aurait dû observer.* C'est ce qui a pu surprendre Fisher.
  
  *Cette seule expérience ne prouve rien* : la valeur $201$ n'est pas rejetée. Fisher s'appuyait sur l'ensemble des expériences de Mendel, dont les résultats lui semblaient trop proches de la théorie. Les historiens en ont longuement discuté. Les lois de Mendel, elles, ont été confirmées depuis.]]
]
]


#place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
#block(width: 100%, inset: 0pt, sticky: true, below: 0.3em)[
  #grid(
    columns: (auto, 1fr, auto),
    column-gutter: 0.5em,
    align: horizon,
    box(fill: rgb("#e8590c"), radius: 3pt, inset: (x: 6pt, y: 3pt))[#text(fill: white, weight: "bold")[6]],
    [#text(weight: "bold")[Mendel et ses petits pois \[autonomous\]]],
    []
  )
]
#[
// <polices-du-corrige>
#set text(font: "Shantell Sans", weight: "light")
#show math.equation: set text(font: "Chiphre Math")
// </polices-du-corrige>
#block(width: 100%, fill: rgb("#f0f0f0"), inset: 10pt, radius: 4pt, above: 0.5em)[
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
  Un modèle simple, avec deux facteurs tirés au hasard, prévoit une proportion de graines ridées. On la confronte aux récoltes, sans oublier qu'un modèle non rejeté n'est pas un modèle prouvé.
  ]
  
  #ubu-item(numbering("1)", 1), w: "1)", tete: [On note sur l'arbre le facteur reçu du premier parent, puis celui reçu du second.])[#import "@preview/cetz:0.3.0"
  
  #layout(size => {
  let tree = cetz.canvas({
    import cetz.draw: *
  
    // Styles
    set-style(
      content: (padding: 0.1),
      stroke: black
    )
  
    line((0.8, -3), (3, -1.5))
    content((1.76, -2.04), text(size: 0.8em)[$1/2$])
    content((3.4, -1.5), $R$)
    line((3.8, -1.5), (6, -0.75))
    content((4.82, -0.89), text(size: 0.8em)[$1/2$])
    content((6.550000000000001, -0.75), $R$)
    line((3.8, -1.5), (6, -2.25))
    content((4.98, -1.64), text(size: 0.8em)[$1/2$])
    content((6.550000000000001, -2.25), $r$)
    line((0.8, -3), (3, -4.5))
    content((2.04, -3.54), text(size: 0.8em)[$1/2$])
    content((3.4, -4.5), $r$)
    line((3.8, -4.5), (6, -3.75))
    content((4.82, -3.89), text(size: 0.8em)[$1/2$])
    content((6.550000000000001, -3.75), $R$)
    line((3.8, -4.5), (6, -5.25))
    content((4.98, -4.64), text(size: 0.8em)[$1/2$])
    content((6.550000000000001, -5.25), $r$)
  })
  let k = calc.min(1, size.width / measure(tree).width) * 100%
  scale(x: k, y: k, origin: top + left, reflow: true, tree)
  })
  
  Chacun des quatre chemins a la probabilité $display(frac(1, 2)) times display(frac(1, 2))=display(frac(1, 4))$. La graine est ridée seulement si elle reçoit $"r"$ deux fois : *elle est ridée avec la probabilité *#{ show math.equation: set text(weight: "bold"); math.bold($display(frac(1, 4))$) };, et ronde avec la probabilité $display(frac(3, 4))$.
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  Une graine ronde et pure a reçu $"R"$ deux fois, avec la probabilité $display(frac(1, 4))$. La probabilité qu'elle soit pure, sachant qu'elle est ronde, est donc :
  ]
  
  $ frac(1, 4) div frac(3, 4)=frac(1, 3) $
  
  *Une graine ronde sur trois, en moyenne, est pure.*]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 2), w: "1)", tete: [On répète $7 thin 324$ fois la même épreuve, « observer une graine », de façon indépendante. Elle a deux issues : la graine est ridée (succès) ou non. $X$ compte les succès. Dans le modèle, $X$ suit donc la loi $cal(B)(7 thin 324 thin ;display(frac(1, 4)))$. Pour l'autre valeur, on utilise la loi $cal(B)(7 thin 324 thin ;0","26)$. Le logiciel donne :])[#table(
    columns: 3,
    align: (left, left, left),
    table.header([**], [*$0","25$*], [*$0","26$*]),
    [$a$], [$1 thin 759$], [$1 thin 831$],
    [$b$], [$1 thin 904$], [$1 thin 978$],
    [$P(X lt.eq.slant a-1)$], [$0","0248$], [$0","0244$],
    [$P(X lt.eq.slant a)$], [$0","0265$], [$0","0260$],
    [$P(X lt.eq.slant b-1)$], [$0","9744$], [$0","9742$],
    [$P(X lt.eq.slant b)$], [$0","9760$], [$0","9757$]
  )
  
  Le nombre $1 thin 850$ est dans $bracket.l 1 thin 759 thin semi 1 thin 904 bracket.r$ : *la récolte est compatible avec la probabilité *#{ show math.equation: set text(weight: "bold"); math.bold($display(frac(1, 4))$) };. Il est aussi dans $bracket.l 1 thin 831 thin semi 1 thin 978 bracket.r$ : *elle est également compatible avec *#{ show math.equation: set text(weight: "bold"); math.bold($0","26$) };.
  
  *La récolte ne prouve donc pas que la probabilité est *#{ show math.equation: set text(weight: "bold"); math.bold($display(frac(1, 4))$) }; : elle ne permet pas de choisir entre ces deux valeurs. Ce qui parle pour $display(frac(1, 4))$, c'est que le modèle explique cette valeur, alors que rien n'explique $0","26$.]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item-bloc([], w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", avant: ((numbering("1)", 3), "1)"),), tete: [Une plante hybride donne une graine de grande plante avec la probabilité $display(frac(3, 4))$, d'après la question 1). Elle est classée pure si ses $10$ graines donnent toutes de grandes plantes. Les graines sont indépendantes :])[$ (frac(3, 4))^(10) approx 0","0563 $
  
  *L'erreur se produit avec une probabilité d'environ *#{ show math.equation: set text(weight: "bold"); math.bold($0","056$) };, soit plus d'une fois sur $20$.
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  Avec $m$ graines, cette probabilité est $0","75^m$. La fonction $ln$ est strictement croissante, donc :
  ]
  
  #align(center)[#ubu-calcul[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [$0","75^m lt.eq.slant 0","01$], [$<=>$], [$m ln(0","75) lt.eq.slant ln(0","01)$], [],
    [], [$<=>$], [$m gt.eq.slant display(frac(ln(0","01), ln(0","75)))$], []
  )]]
  
  On a divisé par $ln(0","75)$, strictement négatif car $0","75 < 1$ : le sens de l'inégalité change. Or $display(frac(ln(0","01), ln(0","75))) approx 16","008$. *Il faut semer au moins *#{ show math.equation: set text(weight: "bold"); math.bold($17$) };* graines.*]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 2), w: "a)", tete: [D'après la question 1), la plante est pure avec la probabilité $display(frac(1, 3))$, hybride avec la probabilité $display(frac(2, 3))$. Une plante pure ne donne que de grandes plantes : elle est toujours classée pure. Soit $C$ l'évènement « la plante est classée pure ». D'après la formule des probabilités totales :])[#align(center)[#ubu-calcul[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [$P(C)$], [$=$], [$display(frac(1, 3)) times 1+display(frac(2, 3)) times (display(frac(3, 4)))^(10)$], [],
    [], [], [$approx 0","3709$], []
  )]]
  
  *Une grande plante est classée pure avec une probabilité d'environ *#{ show math.equation: set text(weight: "bold"); math.bold($0","3709$) };, et non $display(frac(1, 3))$.]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item-bloc([], w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", avant: ((numbering("1)", 4), "1)"),), tete: [On répète $600$ fois la même épreuve, « tester une plante », de façon indépendante. Le succès est « la plante est classée pure ». $Y$ compte les succès : $Y$ suit la loi $cal(B)(600 thin ;0","3709)$.])[$ E(Y)=600 times 0","3709=222","54 $
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  *Mendel aurait dû attendre en moyenne environ *#{ show math.equation: set text(weight: "bold"); math.bold($223$) };* plantes classées pures, et non *#{ show math.equation: set text(weight: "bold"); math.bold($200$) };, car des plantes hybrides sont classées pures par erreur. Le logiciel donne :
  ]
  
  #table(
    columns: 2,
    align: (left, left),
    table.header([*$k$*], [*$P(Y lt.eq.slant k)$*]),
    [$198$], [$0","0205$],
    [$199$], [$0","0251$],
    [$245$], [$0","9733$],
    [$246$], [$0","9780$]
  )
  
  L'intervalle est $bracket.l 199 thin semi 246 bracket.r$. *La valeur *#{ show math.equation: set text(weight: "bold"); math.bold($201$) };* est dedans, mais de peu : on ne rejette pas le modèle.*]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 2), w: "a)", tete: [Avec la probabilité $0","3709$ :])[#align(center)[#ubu-calcul[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [], [], [$P(199 lt.eq.slant Y lt.eq.slant 201)$], [],
    [], [$=$], [$P(Y lt.eq.slant 201)-P(Y lt.eq.slant 198)$], [],
    [], [], [$approx 0","0370-0","0205$], [],
    [], [], [$approx 0","0165$], []
  )]]
  
  Avec la probabilité $display(frac(1, 3))$, on trouve environ $0","103$, soit six fois plus. *Le résultat est très proche de ce que Mendel attendait, et plutôt loin de ce qu'il aurait dû observer.* C'est ce qui a pu surprendre Fisher.
  
  *Cette seule expérience ne prouve rien* : la valeur $201$ n'est pas rejetée. Fisher s'appuyait sur l'ensemble des expériences de Mendel, dont les résultats lui semblaient trop proches de la théorie. Les historiens en ont longuement discuté. Les lois de Mendel, elles, ont été confirmées depuis.]]
]
]



