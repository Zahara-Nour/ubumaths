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
      [Dénombrement · Pour aller plus loin],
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
      [#text(size: 1.5em, weight: "bold")[Dénombrement · Pour aller plus loin]],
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
  #text(fill: rgb("#fc8f1b"), weight: "bold", size: 1.15em)[#smallcaps[Towards higher education]]
  #v(-0.6em)
  #line(length: 100%, stroke: 1.2pt + rgb("#fc8f1b"))
]

#block(width: 100%, inset: 0pt, sticky: true, below: 0.3em)[
  #grid(
    columns: (auto, 1fr, auto),
    column-gutter: 0.5em,
    align: horizon,
    box(fill: rgb("#e8590c"), radius: 3pt, inset: (x: 6pt, y: 3pt))[#text(fill: white, weight: "bold")[1]],
    [#text(weight: "bold")[Combinations with repetition \[guided\]]],
    []
  )
]
#block(width: 100%, inset: 0pt, above: 0.5em)[
  #show math.equation.where(block: false): set text(top-edge: "bounds", bottom-edge: "bounds")
  #let ubu-colle() = { let m = query(selector(<ubu-coupure>).before(here())); if m.len() == 0 { return true }; let d = m.last(); let w = if page.flipped { page.height } else { page.width }; type(w) != length or d.location().position().x + 2 * d.value > w }
  #let ubu-item(num, body, w: "a)", tete: none) = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; let ligne(x) = [#h(-n)#box(width: n - 0.5em, align(end, num))#h(0.5em)#x]; pad(left: n, if tete == none { ligne(body) } else { block(sticky: ubu-colle(), ligne(tete)); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }
  #let ubu-item-bloc(num, body, w: "a)") = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; pad(left: n, { block(sticky: true, above: 0pt, below: 0pt, place(top + left, dx: -n, box(width: n - 0.5em, align(end, num)))); v(0pt, weak: true); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }
  #let ubu-replie(ligne, cols) = { let c = ligne.clusters(); let n = c.position(x => x != " "); let retrait = calc.min(n + 2, calc.quo(cols, 2)); let bornes = (); let i = 0; let place = cols; let mini = n; while c.len() - i > place { let k = place; while k > mini and c.at(i + k) != " " and c.at(i + k - 1) != " " { k -= 1 }; if k <= mini { k = place }; let fin = i + k; while fin > i and c.at(fin - 1) == " " { fin -= 1 }; bornes.push((i, fin)); i += k; while i < c.len() and c.at(i) == " " { i += 1 }; place = cols - retrait - 2; mini = 0 }; if i < c.len() { bornes.push((i, c.len())) }; (retrait, bornes) }
  #let ubu-plages(corps) = if corps.has("text") { ((corps.text, x => x),) } else if corps.has("children") { corps.children.map(ubu-plages).sum(default: ()) } else if corps.has("child") { let (f, styles) = (corps.func(), corps.styles); ubu-plages(corps.child).map(((t, g)) => (t, x => f(g(x), styles))) } else { () }
  #let ubu-tranche(plages, a, b) = { let i = 0; for (t, g) in plages { let c = t.clusters(); let (d, f) = (calc.max(a - i, 0), calc.min(b - i, c.len())); if d < f { g(c.slice(d, f).join()) }; i += c.len() } }
  #let ubu-code(it) = { show raw.line: l => if l.text.trim() == "" or l.text.len() > 4000 { l } else { box(layout(t => { if t.width.pt().is-infinite() { l } else { let cols = calc.max(8, calc.floor(t.width / measure("0" * 100).width * 100 + 0.001)); if l.text.clusters().len() <= cols { l } else { let plages = ubu-plages(l.body); if plages.map(p => p.at(0)).join() != l.text or plages.map(p => p.at(0).clusters().len()).sum() != l.text.clusters().len() { plages = ((l.text, x => x),) }; let (retrait, bornes) = ubu-replie(l.text, cols); if bornes.len() > 30 { l } else { bornes.map(((a, b)) => ubu-tranche(plages, a, b)).join([#linebreak()#(" " * retrait)#text(fill: luma(110))[↪]#(" ")]) } } } })) }; it }
  // ubumark: fin de l’en-tête
  #block(sticky: true, above: 0pt, below: 0pt)
  #v(0pt, weak: true)
  An ice-cream seller offers $5$ flavours, numbered from $1$ to $5$. A tub contains $3$ scoops. The same flavour may be taken several times, and the order of the scoops in the tub does not matter. How many different tubs can be ordered?
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  A k-tuple takes the order into account; a combination does not allow repetition. Neither of them fits here. These choices are called *combinations with repetition*, and we will learn how to count them.
  ]
  
  #ubu-item(numbering("1)", 1), w: "1)", tete: [*A false trail.*])[#ubu-item(numbering("a)", 1), w: "a)")[First, write down the scoops in the order in which they are served. How many triples of flavours are there, with repetition allowed?]
  #ubu-item(numbering("a)", 2), w: "a)")[A student writes: "The order does not matter, so I divide by $3!$." Calculate this result. Why must it be wrong?]
  #ubu-item(numbering("a)", 3), w: "a)")[How many triples give the tub "flavours $1$, $2$ and $3$"? The tub "two scoops of flavour $1$ and one of flavour $2$"? The tub "three scoops of flavour $1$"? Explain the student's mistake.]]
  #ubu-item(numbering("1)", 2), w: "1)")[*A new tool: stars and bars.*
  
  Walk past the containers in order, from flavour $1$ to flavour $5$. Write the letter S (a star) for each scoop taken, and the letter B (a bar) each time you move on to the next container. There are $5$ containers, so $4$ bars are written.
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  #emph[Example.]; The word SSBBSBB reads as follows: two scoops of flavour $1$, then a bar; none of flavour $2$, then a bar; one of flavour $3$, then a bar; none of flavour $4$, then a bar; none of flavour $5$.
  ]
  
  #ubu-item(numbering("a)", 1), w: "a)")[Which tub corresponds to the word BSBSBBS? Which word corresponds to the tub "three scoops of flavour $4$"?]
  #ubu-item(numbering("a)", 2), w: "a)")[Explain why each tub corresponds to exactly one word made of $3$ letters S and $4$ letters B. Deduce that there are $binom(7, 3)$ tubs, and calculate this number.]
  #ubu-item(numbering("a)", 3), w: "a)")[Check this result: count separately the tubs that have three different flavours, exactly two flavours, only one flavour.]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 3), w: "1)", tete: [*The general case.* Let $n$ and $k$ be two integers, $n gt.eq.slant 1$ and $k gt.eq.slant 1$. We choose $k$ objects from $n$ kinds. Repetition is allowed and the order does not matter.])[#ubu-item(numbering("a)", 1), w: "a)", tete: [How many letters S and how many letters B are there in the word associated with a choice? Deduce that the number of choices is:])[$ binom(n+k-1, k) $]
  #ubu-item(numbering("a)", 2), w: "a)")[A domino carries two numbers from $0$ to $6$, equal or not. In a set, each possible domino appears exactly once. How many dominoes are there?]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 3), w: "a)", tete: [We share out $10$ identical sweets among $4$ children. Let $x_1$, $x_2$, $x_3$, $x_4$ be the numbers of sweets received by each of them. Explain why the number of ways to share them out is the number of solutions, in non-negative integers, of the equation:])[$ x_1+x_2+x_3+x_4=10 $
  
  Calculate this number.]
  #ubu-item(numbering("a)", 4), w: "a)")[Same question if each child must receive at least one sweet. You may start by giving one sweet to each child.]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 4), w: "1)", tete: [*Be careful with probabilities.* We roll three identical fair dice. We write down the three numbers obtained, without taking the order into account.])[#ubu-item(numbering("a)", 1), w: "a)")[Show that there are $56$ possible results.]
  #ubu-item(numbering("a)", 2), w: "a)")[To calculate a probability, imagine that the dice have three different colours. How many equally likely triples are there then? Deduce the probability of getting three $1$s, then that of getting two $1$s and one $2$, then that of getting one $1$, one $2$ and one $3$.]
  #ubu-item(numbering("a)", 3), w: "a)")[A student claims: "There are $56$ results, so each one has probability $display(frac(1, 56))$." What would you answer?]]
  #ubu-item(numbering("1)", 5), w: "1)")[*A second proof.* We describe a choice of $k$ objects by the list of the numbers of their kinds, in increasing order: $a_1 lt.eq.slant a_2 lt.eq.slant...lt.eq.slant a_k$, where each $a_i$ is an integer from $1$ to $n$. For example, the tub SSBBSBB is described by the list $(1 thin ;1 thin ;3)$.
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  We increase the first number by $0$, the second by $1$, the third by $2$, and so on: for every $i$ from $1$ to $k$, let $b_i=a_i+i-1$.
  ]
  
  #ubu-item(numbering("a)", 1), w: "a)")[With $n = 5$ and $k = 3$, calculate the list $(b_1 thin ;b_2 thin ;b_3)$ obtained from $(1 thin ;1 thin ;3)$, from $(2 thin ;4 thin ;4)$ and from $(5 thin ;5 thin ;5)$.]
  #ubu-item(numbering("a)", 2), w: "a)")[Show that the numbers $b_1$, $b_2$, …, $b_k$ are in strictly increasing order and lie between $1$ and $n + k - 1$.]
  #ubu-item(numbering("a)", 3), w: "a)")[Conversely, take integers $b_1<b_2<...<b_k$ lying between $1$ and $n + k - 1$. Show that they come from exactly one list $a_1 lt.eq.slant a_2 lt.eq.slant...lt.eq.slant a_k$. In this way, obtain the formula of question 3) a) again.]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 6), w: "1)", tete: [*Checking with a program.*])[#ubu-item(numbering("a)", 1), w: "a)", tete: [The following program runs through the increasing lists of three flavours. Fill in the dots, then run the program.])[#ubu-code(```
  total = 0
  for p1 in range(1, 6):
      for p2 in range(......, 6):
          for p3 in range(......, 6):
              total = total + 1
  print(total)
  ```)]
  #ubu-item(numbering("a)", 2), w: "a)")[How should it be modified to obtain the number of results for the three dice?]]

]


#place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
#block(width: 100%, inset: 0pt, sticky: true, below: 0.3em)[
  #grid(
    columns: (auto, 1fr, auto),
    column-gutter: 0.5em,
    align: horizon,
    box(fill: rgb("#e8590c"), radius: 3pt, inset: (x: 6pt, y: 3pt))[#text(fill: white, weight: "bold")[2]],
    [#text(weight: "bold")[Combinations with repetition \[autonomous\]]],
    []
  )
]
#block(width: 100%, inset: 0pt, above: 0.5em)[
  #show math.equation.where(block: false): set text(top-edge: "bounds", bottom-edge: "bounds")
  #let ubu-colle() = { let m = query(selector(<ubu-coupure>).before(here())); if m.len() == 0 { return true }; let d = m.last(); let w = if page.flipped { page.height } else { page.width }; type(w) != length or d.location().position().x + 2 * d.value > w }
  #let ubu-item(num, body, w: "a)", tete: none) = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; let ligne(x) = [#h(-n)#box(width: n - 0.5em, align(end, num))#h(0.5em)#x]; pad(left: n, if tete == none { ligne(body) } else { block(sticky: ubu-colle(), ligne(tete)); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }
  #let ubu-item-bloc(num, body, w: "a)") = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; pad(left: n, { block(sticky: true, above: 0pt, below: 0pt, place(top + left, dx: -n, box(width: n - 0.5em, align(end, num)))); v(0pt, weak: true); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }
  #let ubu-replie(ligne, cols) = { let c = ligne.clusters(); let n = c.position(x => x != " "); let retrait = calc.min(n + 2, calc.quo(cols, 2)); let bornes = (); let i = 0; let place = cols; let mini = n; while c.len() - i > place { let k = place; while k > mini and c.at(i + k) != " " and c.at(i + k - 1) != " " { k -= 1 }; if k <= mini { k = place }; let fin = i + k; while fin > i and c.at(fin - 1) == " " { fin -= 1 }; bornes.push((i, fin)); i += k; while i < c.len() and c.at(i) == " " { i += 1 }; place = cols - retrait - 2; mini = 0 }; if i < c.len() { bornes.push((i, c.len())) }; (retrait, bornes) }
  #let ubu-plages(corps) = if corps.has("text") { ((corps.text, x => x),) } else if corps.has("children") { corps.children.map(ubu-plages).sum(default: ()) } else if corps.has("child") { let (f, styles) = (corps.func(), corps.styles); ubu-plages(corps.child).map(((t, g)) => (t, x => f(g(x), styles))) } else { () }
  #let ubu-tranche(plages, a, b) = { let i = 0; for (t, g) in plages { let c = t.clusters(); let (d, f) = (calc.max(a - i, 0), calc.min(b - i, c.len())); if d < f { g(c.slice(d, f).join()) }; i += c.len() } }
  #let ubu-code(it) = { show raw.line: l => if l.text.trim() == "" or l.text.len() > 4000 { l } else { box(layout(t => { if t.width.pt().is-infinite() { l } else { let cols = calc.max(8, calc.floor(t.width / measure("0" * 100).width * 100 + 0.001)); if l.text.clusters().len() <= cols { l } else { let plages = ubu-plages(l.body); if plages.map(p => p.at(0)).join() != l.text or plages.map(p => p.at(0).clusters().len()).sum() != l.text.clusters().len() { plages = ((l.text, x => x),) }; let (retrait, bornes) = ubu-replie(l.text, cols); if bornes.len() > 30 { l } else { bornes.map(((a, b)) => ubu-tranche(plages, a, b)).join([#linebreak()#(" " * retrait)#text(fill: luma(110))[↪]#(" ")]) } } } })) }; it }
  // ubumark: fin de l’en-tête
  #block(sticky: true, above: 0pt, below: 0pt)
  #v(0pt, weak: true)
  An ice-cream seller offers $5$ flavours. A tub contains $3$ scoops. The same flavour may be taken several times, and the order of the scoops does not matter. A student counts the tubs: "There are $5^3$ ways to choose three scoops in order. The order does not matter, so I divide by $3!$." We will correct this mistake and count, more generally, *combinations with repetition*.
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  *The tool: stars and bars.* Walk past the containers in order, from flavour $1$ to flavour $5$. Write the letter S (a star) for each scoop taken, and the letter B (a bar) each time you move on to the next container. #emph[Example.]; The word SSBBSBB contains $3$ stars and $4$ bars: two scoops of flavour $1$, none of flavour $2$, one of flavour $3$, none of flavours $4$ and $5$.
  ]
  
  #ubu-item(numbering("1)", 1), w: "1)", tete: [*Counting the tubs.* Show that the student's result is impossible, and explain the mistake. Using stars and bars, find the number of tubs. Then prove that, for all integers $n gt.eq.slant 1$ and $k gt.eq.slant 1$, the number of ways to choose $k$ objects from $n$ kinds, with repetition and without order, is:])[$ binom(n+k-1, k) $]
  #ubu-item(numbering("1)", 2), w: "1)")[*Sharing sweets.* In how many ways can $10$ identical sweets be shared out among $4$ children? What if each child must receive at least one?]
  #ubu-item(numbering("1)", 3), w: "1)")[*Rolling three dice.* We roll three identical fair dice and write down the three numbers obtained, without taking the order into account. How many possible results are there? A student deduces the probability of getting one $1$, one $2$ and one $3$ by dividing $1$ by this number. Explain the mistake and calculate the correct probability. Compare it with the probability of getting three $1$s.]

]


#place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
#block(width: 100%, inset: 0pt, sticky: true, below: 0.3em)[
  #grid(
    columns: (auto, 1fr, auto),
    column-gutter: 0.5em,
    align: horizon,
    box(fill: rgb("#e8590c"), radius: 3pt, inset: (x: 6pt, y: 3pt))[#text(fill: white, weight: "bold")[3]],
    [#text(weight: "bold")[The inclusion–exclusion principle \[guided\]]],
    []
  )
]
#block(width: 100%, inset: 0pt, above: 0.5em)[
  #show math.equation.where(block: false): set text(top-edge: "bounds", bottom-edge: "bounds")
  #let ubu-colle() = { let m = query(selector(<ubu-coupure>).before(here())); if m.len() == 0 { return true }; let d = m.last(); let w = if page.flipped { page.height } else { page.width }; type(w) != length or d.location().position().x + 2 * d.value > w }
  #let ubu-item(num, body, w: "a)", tete: none) = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; let ligne(x) = [#h(-n)#box(width: n - 0.5em, align(end, num))#h(0.5em)#x]; pad(left: n, if tete == none { ligne(body) } else { block(sticky: ubu-colle(), ligne(tete)); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }
  #let ubu-item-bloc(num, body, w: "a)") = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; pad(left: n, { block(sticky: true, above: 0pt, below: 0pt, place(top + left, dx: -n, box(width: n - 0.5em, align(end, num)))); v(0pt, weak: true); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }
  #let ubu-replie(ligne, cols) = { let c = ligne.clusters(); let n = c.position(x => x != " "); let retrait = calc.min(n + 2, calc.quo(cols, 2)); let bornes = (); let i = 0; let place = cols; let mini = n; while c.len() - i > place { let k = place; while k > mini and c.at(i + k) != " " and c.at(i + k - 1) != " " { k -= 1 }; if k <= mini { k = place }; let fin = i + k; while fin > i and c.at(fin - 1) == " " { fin -= 1 }; bornes.push((i, fin)); i += k; while i < c.len() and c.at(i) == " " { i += 1 }; place = cols - retrait - 2; mini = 0 }; if i < c.len() { bornes.push((i, c.len())) }; (retrait, bornes) }
  #let ubu-plages(corps) = if corps.has("text") { ((corps.text, x => x),) } else if corps.has("children") { corps.children.map(ubu-plages).sum(default: ()) } else if corps.has("child") { let (f, styles) = (corps.func(), corps.styles); ubu-plages(corps.child).map(((t, g)) => (t, x => f(g(x), styles))) } else { () }
  #let ubu-tranche(plages, a, b) = { let i = 0; for (t, g) in plages { let c = t.clusters(); let (d, f) = (calc.max(a - i, 0), calc.min(b - i, c.len())); if d < f { g(c.slice(d, f).join()) }; i += c.len() } }
  #let ubu-code(it) = { show raw.line: l => if l.text.trim() == "" or l.text.len() > 4000 { l } else { box(layout(t => { if t.width.pt().is-infinite() { l } else { let cols = calc.max(8, calc.floor(t.width / measure("0" * 100).width * 100 + 0.001)); if l.text.clusters().len() <= cols { l } else { let plages = ubu-plages(l.body); if plages.map(p => p.at(0)).join() != l.text or plages.map(p => p.at(0).clusters().len()).sum() != l.text.clusters().len() { plages = ((l.text, x => x),) }; let (retrait, bornes) = ubu-replie(l.text, cols); if bornes.len() > 30 { l } else { bornes.map(((a, b)) => ubu-tranche(plages, a, b)).join([#linebreak()#(" " * retrait)#text(fill: luma(110))[↪]#(" ")]) } } } })) }; it }
  // ubumark: fin de l’en-tête
  #block(sticky: true, above: 0pt, below: 0pt)
  #v(0pt, weak: true)
  To count the elements of a union of sets, we add up their numbers of elements. But an element that belongs to several sets is then counted several times. The *inclusion–exclusion principle* corrects these repetitions.
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  *Notation.* The number of elements of a finite set $A$ is written $|A|$. For example, if $A= brace.l 1 thin ;2 thin ;3 thin ;4 brace.r$ and $B= brace.l 3 thin ;4 thin ;5 brace.r$, then $|A|=4$, $|B|=3$, $|A sect B|=2$ and $|A union B|=5$.
  ]
  
  #import "@preview/cetz:0.3.0"
  
  #align(center)[
  #cetz.canvas({
    import cetz.draw: *
    scale(x: 1.0833, y: 1.0833)
    rect((-3, -2.9), (3, 2.5), stroke: none)
    content((-3, 2.5), anchor: "north-west", box(width: 6.5cm, height: 5.85cm, clip: true, place(top + left, dx: -1cm, dy: -1cm, cetz.canvas({
      import cetz.draw: *
      scale(x: 1.0833, y: 1.0833)
      rect((-3.923, -3.823), (3.923, 3.423), stroke: none)
      // element circ_2
      circle((-1, 0.6), radius: 1.7, stroke: rgb("#2563eb") + 2pt, fill: none)
      // element circ_4
      circle((1, 0.6), radius: 1.7, stroke: rgb("#b65a00") + 2pt, fill: none)
      // element circ_6
      circle((0, -1), radius: 1.7, stroke: rgb("#000000") + 2pt, fill: none)
      // element txt_7
      // element txt_8
      // element txt_9
    }))))
    content((-1.8, 1), text(size: 9pt, fill: rgb("#2563eb"), "A"))
    content((1.8, 1), text(size: 9pt, fill: rgb("#b65a00"), "B"))
    content((0, -2), text(size: 9pt, fill: rgb("#000000"), "C"))
  })
  ]
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 1), w: "1)", tete: [*Two sets, then three.* Let $A$, $B$ and $C$ be three finite sets.])[#ubu-item(numbering("a)", 1), w: "a)")[Explain why $|A union B|=|A|+|B|-|A sect B|$.]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 2), w: "a)", tete: [We accept that $(A union B) sect C$ is the union of $A sect C$ and $B sect C$ (this can be seen on the figure). By applying the previous formula twice, show that:])[#align(center)[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [$|A union B union C|$], [$=$], [$|A|+|B|+|C|$], [],
    [], [], [$-|A sect B|-|A sect C|-|B sect C|$], [],
    [], [], [$+|A sect B sect C|$], []
  )]]
  #ubu-item(numbering("a)", 3), w: "a)")[Among the integers from $1$ to $1 thin 000$, let $A$ be the set of multiples of $2$, $B$ the set of multiples of $3$ and $C$ the set of multiples of $5$. We accept that the integers that are multiples of both $2$ and $3$ are the multiples of $6$, and similarly with $10$, $15$ and $30$. How many integers from $1$ to $1 thin 000$ are multiples of $2$, of $3$ or of $5$? How many are not multiples of any of these three numbers?]]
  #ubu-item(numbering("1)", 2), w: "1)")[*The general case.* Now consider $n$ finite sets $A_1$, $A_2$, …, $A_n$. The *inclusion–exclusion principle* says that the number of elements of their union is obtained as follows: add the numbers of elements of the sets; subtract those of all the intersections of two sets; add those of all the intersections of three sets; and so on, with alternating signs, up to the intersection of the $n$ sets.
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  To prove it, take an element $x$ of the union and find how many times it is counted. Let $r$ be the number of sets that contain $x$, with $r gt.eq.slant 1$.
  ]
  
  #ubu-item(numbering("a)", 1), w: "a)")[Suppose that $r = 3$. How many times is $x$ counted in the single sets? In the intersections of two sets? Of three sets? Of four sets or more? What is the overall count?]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 2), w: "a)", tete: [In the general case, explain why the overall count is the following number, where the sign of the last term is $+$ if $r$ is odd and $-$ if $r$ is even:])[$ binom(r, 1)-binom(r, 2)+binom(r, 3)-...plus.minus binom(r, r) $]
  #ubu-item(numbering("a)", 3), w: "a)")[Let $S$ be a set with $r$ elements. Fix an element $s$ of $S$. With each subset $T$ of $S$, associate the subset obtained by changing the presence of $s$: remove $s$ if it is in $T$, add it otherwise. For example, if $S= brace.l s thin ;t brace.r$, the subset $brace.l t brace.r$ is associated with $brace.l s thin ;t brace.r$, and the empty set with $brace.l s brace.r$. Show that $S$ has as many subsets with an even number of elements as subsets with an odd number of elements.]
  #ubu-item(numbering("a)", 4), w: "a)")[Deduce that $x$ is counted exactly once, then conclude.]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 3), w: "1)", tete: [*Presents for everyone.* We give out $5$ presents, all different, to $3$ children, numbered from $1$ to $3$. We want to count the distributions in which each child receives at least one present.])[#ubu-item(numbering("a)", 1), w: "a)")[How many distributions are there altogether, if a child may receive nothing?]
  #ubu-item(numbering("a)", 2), w: "a)")[Let $A_i$ be the set of distributions in which child number $i$ receives nothing. Calculate $|A_1|$, $|A_1 sect A_2|$ and $|A_1 sect A_2 sect A_3|$.]
  #ubu-item(numbering("a)", 3), w: "a)")[Using the inclusion–exclusion principle, calculate the number of distributions in which at least one child receives nothing. Conclude.]
  #ubu-item(numbering("a)", 4), w: "a)")[Do the same with $6$ different presents and $4$ children.]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 4), w: "1)", tete: [*Seeing all six faces.* We roll a fair six-sided die $10$ times. We want the probability that each of the six faces comes up at least once.])[#ubu-item(numbering("a)", 1), w: "a)")[Describe the sample space and give the number of outcomes.]
  #ubu-item(numbering("a)", 2), w: "a)")[Choose $k$ faces, with $1 lt.eq.slant k lt.eq.slant 6$. How many outcomes contain none of these $k$ faces?]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 3), w: "a)", tete: [Deduce that the number of outcomes in which all six faces appear is:])[#align(center)[#grid(
    columns: (auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, left + horizon),
    [$$], [$6^(10)-6 times 5^(10)+15 times 4^(10)$],
    [$$], [$-20 times 3^(10)+15 times 2^(10)-6$]
  )]
  
  Calculate the required probability. Give an approximate value to within $0.001$.]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 5), w: "1)", tete: [*How many rolls?* We now roll the die $m$ times. We want the smallest integer $m$ for which there is more than one chance in two of seeing all six faces.])[#ubu-item(numbering("a)", 1), w: "a)", tete: [In Python, `comb(6, k)` returns $binom(6, k)$. Complete the program.])[#ubu-code(```
  from math import comb
  
  def proba(m):
      total = 0
      for k in range(0, 7):
          signe = (-1) ** k
          nombre = ............
          total = total + signe * nombre
      return total / 6 ** m
  
  m = 6
  while proba(m) <= 0.5:
      m = ......
  print(m, proba(m))
  ```)]
  #ubu-item(numbering("a)", 2), w: "a)")[Run the program and conclude.]]

]


#place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
#block(width: 100%, inset: 0pt, sticky: true, below: 0.3em)[
  #grid(
    columns: (auto, 1fr, auto),
    column-gutter: 0.5em,
    align: horizon,
    box(fill: rgb("#e8590c"), radius: 3pt, inset: (x: 6pt, y: 3pt))[#text(fill: white, weight: "bold")[4]],
    [#text(weight: "bold")[The inclusion–exclusion principle \[autonomous\]]],
    []
  )
]
#block(width: 100%, inset: 0pt, above: 0.5em)[
  #show math.equation.where(block: false): set text(top-edge: "bounds", bottom-edge: "bounds")
  #let ubu-colle() = { let m = query(selector(<ubu-coupure>).before(here())); if m.len() == 0 { return true }; let d = m.last(); let w = if page.flipped { page.height } else { page.width }; type(w) != length or d.location().position().x + 2 * d.value > w }
  #let ubu-item(num, body, w: "a)", tete: none) = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; let ligne(x) = [#h(-n)#box(width: n - 0.5em, align(end, num))#h(0.5em)#x]; pad(left: n, if tete == none { ligne(body) } else { block(sticky: ubu-colle(), ligne(tete)); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }
  #let ubu-item-bloc(num, body, w: "a)") = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; pad(left: n, { block(sticky: true, above: 0pt, below: 0pt, place(top + left, dx: -n, box(width: n - 0.5em, align(end, num)))); v(0pt, weak: true); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }
  #let ubu-replie(ligne, cols) = { let c = ligne.clusters(); let n = c.position(x => x != " "); let retrait = calc.min(n + 2, calc.quo(cols, 2)); let bornes = (); let i = 0; let place = cols; let mini = n; while c.len() - i > place { let k = place; while k > mini and c.at(i + k) != " " and c.at(i + k - 1) != " " { k -= 1 }; if k <= mini { k = place }; let fin = i + k; while fin > i and c.at(fin - 1) == " " { fin -= 1 }; bornes.push((i, fin)); i += k; while i < c.len() and c.at(i) == " " { i += 1 }; place = cols - retrait - 2; mini = 0 }; if i < c.len() { bornes.push((i, c.len())) }; (retrait, bornes) }
  #let ubu-plages(corps) = if corps.has("text") { ((corps.text, x => x),) } else if corps.has("children") { corps.children.map(ubu-plages).sum(default: ()) } else if corps.has("child") { let (f, styles) = (corps.func(), corps.styles); ubu-plages(corps.child).map(((t, g)) => (t, x => f(g(x), styles))) } else { () }
  #let ubu-tranche(plages, a, b) = { let i = 0; for (t, g) in plages { let c = t.clusters(); let (d, f) = (calc.max(a - i, 0), calc.min(b - i, c.len())); if d < f { g(c.slice(d, f).join()) }; i += c.len() } }
  #let ubu-code(it) = { show raw.line: l => if l.text.trim() == "" or l.text.len() > 4000 { l } else { box(layout(t => { if t.width.pt().is-infinite() { l } else { let cols = calc.max(8, calc.floor(t.width / measure("0" * 100).width * 100 + 0.001)); if l.text.clusters().len() <= cols { l } else { let plages = ubu-plages(l.body); if plages.map(p => p.at(0)).join() != l.text or plages.map(p => p.at(0).clusters().len()).sum() != l.text.clusters().len() { plages = ((l.text, x => x),) }; let (retrait, bornes) = ubu-replie(l.text, cols); if bornes.len() > 30 { l } else { bornes.map(((a, b)) => ubu-tranche(plages, a, b)).join([#linebreak()#(" " * retrait)#text(fill: luma(110))[↪]#(" ")]) } } } })) }; it }
  // ubumark: fin de l’en-tête
  #block(sticky: true, above: 0pt, below: 0pt)
  #v(0pt, weak: true)
  To count the elements of a union of sets, we must avoid counting the same element several times. This is the purpose of the *inclusion–exclusion principle*.
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  *The tool.* The number of elements of a finite set $A$ is written $|A|$. For two sets, a common element is counted twice in the sum $|A|+|B|$, so:
  ]
  
  $ |A union B|=|A|+|B|-|A sect B| $
  
  For example, if $A= brace.l 1 thin ;2 thin ;3 thin ;4 brace.r$ and $B= brace.l 3 thin ;4 thin ;5 brace.r$, then $|A union B|=4+3-2=5$.
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  *The general case.* For $n$ finite sets $A_1$, $A_2$, …, $A_n$, the number of elements of the union is obtained as follows: add the numbers of elements of the sets; subtract those of all the intersections of two sets; add those of all the intersections of three sets; and so on, with alternating signs, up to the intersection of the $n$ sets.
  ]
  
  #ubu-item(numbering("1)", 1), w: "1)")[*Three sets.* Write the formula for three sets $A$, $B$ and $C$, and prove it from the formula for two sets. We accept that $(A union B) sect C$ is the union of $A sect C$ and $B sect C$. How many integers from $1$ to $1 thin 000$ are not multiples of $2$, nor of $3$, nor of $5$? We accept that the common multiples of $2$ and $3$ are the multiples of $6$, and similarly with $10$, $15$ and $30$.]
  #ubu-item(numbering("1)", 2), w: "1)")[*The general proof.* Let $S$ be a set with $r$ elements, with $r gt.eq.slant 1$, and let $s$ be a fixed element of $S$. With each subset of $S$, associate the subset obtained by removing $s$ if it is present, and adding it otherwise. Deduce that $S$ has as many subsets with an even number of elements as subsets with an odd number of elements. Then prove the inclusion–exclusion principle: take an element $x$ of the union, let $r$ be the number of sets that contain it, and show that $x$ is counted exactly once.]
  #ubu-item(numbering("1)", 3), w: "1)")[*Presents for everyone.* We give out $5$ presents, all different, to $3$ children. How many distributions give at least one present to each child? You may introduce, for each child, the set of distributions in which that child receives nothing. Same question with $6$ different presents and $4$ children.]
  #ubu-item(numbering("1)", 4), w: "1)")[*Seeing all six faces.* We roll a fair six-sided die $10$ times. Calculate the probability that each of the six faces comes up at least once. With a program or a calculator, find the smallest number of rolls for which this probability exceeds $display(frac(1, 2))$.]

]


#place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
#block(width: 100%, sticky: true, above: 3.5em, below: 1em)[
  #text(fill: rgb("#fc8f1b"), weight: "bold", size: 1.15em)[#smallcaps[Beyond the syllabus]]
  #v(-0.6em)
  #line(length: 100%, stroke: 1.2pt + rgb("#fc8f1b"))
]

#block(width: 100%, inset: 0pt, sticky: true, below: 0.3em)[
  #grid(
    columns: (auto, 1fr, auto),
    column-gutter: 0.5em,
    align: horizon,
    box(fill: rgb("#e8590c"), radius: 3pt, inset: (x: 6pt, y: 3pt))[#text(fill: white, weight: "bold")[5]],
    [#text(weight: "bold")[The Catalan numbers \[guided\]]],
    []
  )
]
#block(width: 100%, inset: 0pt, above: 0.5em)[
  #show math.equation.where(block: false): set text(top-edge: "bounds", bottom-edge: "bounds")
  #let ubu-colle() = { let m = query(selector(<ubu-coupure>).before(here())); if m.len() == 0 { return true }; let d = m.last(); let w = if page.flipped { page.height } else { page.width }; type(w) != length or d.location().position().x + 2 * d.value > w }
  #let ubu-item(num, body, w: "a)", tete: none) = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; let ligne(x) = [#h(-n)#box(width: n - 0.5em, align(end, num))#h(0.5em)#x]; pad(left: n, if tete == none { ligne(body) } else { block(sticky: ubu-colle(), ligne(tete)); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }
  #let ubu-item-bloc(num, body, w: "a)") = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; pad(left: n, { block(sticky: true, above: 0pt, below: 0pt, place(top + left, dx: -n, box(width: n - 0.5em, align(end, num)))); v(0pt, weak: true); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }
  #let ubu-replie(ligne, cols) = { let c = ligne.clusters(); let n = c.position(x => x != " "); let retrait = calc.min(n + 2, calc.quo(cols, 2)); let bornes = (); let i = 0; let place = cols; let mini = n; while c.len() - i > place { let k = place; while k > mini and c.at(i + k) != " " and c.at(i + k - 1) != " " { k -= 1 }; if k <= mini { k = place }; let fin = i + k; while fin > i and c.at(fin - 1) == " " { fin -= 1 }; bornes.push((i, fin)); i += k; while i < c.len() and c.at(i) == " " { i += 1 }; place = cols - retrait - 2; mini = 0 }; if i < c.len() { bornes.push((i, c.len())) }; (retrait, bornes) }
  #let ubu-plages(corps) = if corps.has("text") { ((corps.text, x => x),) } else if corps.has("children") { corps.children.map(ubu-plages).sum(default: ()) } else if corps.has("child") { let (f, styles) = (corps.func(), corps.styles); ubu-plages(corps.child).map(((t, g)) => (t, x => f(g(x), styles))) } else { () }
  #let ubu-tranche(plages, a, b) = { let i = 0; for (t, g) in plages { let c = t.clusters(); let (d, f) = (calc.max(a - i, 0), calc.min(b - i, c.len())); if d < f { g(c.slice(d, f).join()) }; i += c.len() } }
  #let ubu-code(it) = { show raw.line: l => if l.text.trim() == "" or l.text.len() > 4000 { l } else { box(layout(t => { if t.width.pt().is-infinite() { l } else { let cols = calc.max(8, calc.floor(t.width / measure("0" * 100).width * 100 + 0.001)); if l.text.clusters().len() <= cols { l } else { let plages = ubu-plages(l.body); if plages.map(p => p.at(0)).join() != l.text or plages.map(p => p.at(0).clusters().len()).sum() != l.text.clusters().len() { plages = ((l.text, x => x),) }; let (retrait, bornes) = ubu-replie(l.text, cols); if bornes.len() > 30 { l } else { bornes.map(((a, b)) => ubu-tranche(plages, a, b)).join([#linebreak()#(" " * retrait)#text(fill: luma(110))[↪]#(" ")]) } } } })) }; it }
  // ubumark: fin de l’en-tête
  #block(sticky: true, above: 0pt, below: 0pt)
  #v(0pt, weak: true)
  At a ticket office, admission costs €$5$. A queue of $2 n$ customers is waiting, with $n gt.eq.slant 1$: $n$ customers have a single banknote, worth €$5$, and the $n$ others have a single banknote, worth €$10$. The till is empty at the start. Each customer who pays with €$10$ must receive a €$5$ note. In how many orders can the queue go through without the cashier getting stuck?
  
  *The code.* We write one letter per customer, in the order of the queue: U ("up") if the customer pays with a €$5$ note, D ("down") if the customer pays with a €$10$ note. So a queue is a word made of $n$ letters U and $n$ letters D.
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  We draw the corresponding path: it starts at height $0$, goes up by $1$ for each U and down by $1$ for each D. The height is the number of €$5$ notes in the till. We say that the queue *goes through* if the height is never negative; otherwise, it is *stuck*. Let $c(n)$ be the number of queues of $2 n$ customers that go through: these are the *Catalan numbers*.
  ]
  
  #ubu-item(numbering("1)", 1), w: "1)", tete: [*Short queues.*])[#ubu-item(numbering("a)", 1), w: "a)")[Calculate the successive heights for the queues UUDD and UDDU. Which one goes through?]
  #ubu-item(numbering("a)", 2), w: "a)")[List the queues that go through for $n = 1$, $n = 2$, then $n = 3$. Deduce $c(1)$, $c(2)$ and $c(3)$.]
  #ubu-item(numbering("a)", 3), w: "a)")[Explain why there are $binom(2n, n)$ queues of $2 n$ customers altogether, stuck or not.]]
  #ubu-item(numbering("1)", 2), w: "1)")[*A new tool: reflection.* We now draw the whole path, even for a stuck queue. This path goes below height $0$: since it changes by $1$ at each step, it passes through height $-1$. Mark its *first* visit to $-1$. Keep the beginning of the path up to this visit; in all the rest, replace each U by a D and each D by a U. The rest of the path is thus replaced by its mirror image in the line at height $-1$. The new path is called the *reflected path*.
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  On the figure, the queue is UDDUUUDD (in blue). The end of the reflected path is in dotted orange.
  ]
  
  #import "@preview/cetz:0.3.0"
  
  #align(center)[
  #cetz.canvas({
    import cetz.draw: *
    scale(x: 0.6842, y: 0.6842)
    rect((-1, -4.5), (8.5, 2.5), stroke: none)
    // grille
    line((-1, -4.5), (-1, 2.5), stroke: 0.3pt + luma(205))
    line((0, -4.5), (0, 2.5), stroke: 0.3pt + luma(205))
    line((1, -4.5), (1, 2.5), stroke: 0.3pt + luma(205))
    line((2, -4.5), (2, 2.5), stroke: 0.3pt + luma(205))
    line((3, -4.5), (3, 2.5), stroke: 0.3pt + luma(205))
    line((4, -4.5), (4, 2.5), stroke: 0.3pt + luma(205))
    line((5, -4.5), (5, 2.5), stroke: 0.3pt + luma(205))
    line((6, -4.5), (6, 2.5), stroke: 0.3pt + luma(205))
    line((7, -4.5), (7, 2.5), stroke: 0.3pt + luma(205))
    line((8, -4.5), (8, 2.5), stroke: 0.3pt + luma(205))
    line((-1, -4), (8.5, -4), stroke: 0.3pt + luma(205))
    line((-1, -3), (8.5, -3), stroke: 0.3pt + luma(205))
    line((-1, -2), (8.5, -2), stroke: 0.3pt + luma(205))
    line((-1, -1), (8.5, -1), stroke: 0.3pt + luma(205))
    line((-1, 0), (8.5, 0), stroke: 0.3pt + luma(205))
    line((-1, 1), (8.5, 1), stroke: 0.3pt + luma(205))
    line((-1, 2), (8.5, 2), stroke: 0.3pt + luma(205))
    content((-1, 2.5), anchor: "north-west", box(width: 6.5cm, height: 4.789cm, clip: true, place(top + left, dx: -1cm, dy: -1cm, cetz.canvas({
      import cetz.draw: *
      scale(x: 0.6842, y: 0.6842)
      rect((-2.462, -5.962), (9.962, 3.962), stroke: none)
      // element seg_3
      line((0, 0), (8, 0), stroke: rgb("#000000") + 2pt)
      // element seg_6
      line((0, -1), (8, -1), stroke: rgb("#6c727e") + 2pt)
      // element seg_9
      line((0, 0), (1, 1), stroke: rgb("#2563eb") + 3pt)
      // element seg_12
      line((1, 1), (2, 0), stroke: rgb("#2563eb") + 3pt)
      // element seg_15
      line((2, 0), (3, -1), stroke: rgb("#2563eb") + 3pt)
      // element seg_18
      line((3, -1), (4, 0), stroke: rgb("#2563eb") + 3pt)
      // element seg_21
      line((4, 0), (5, 1), stroke: rgb("#2563eb") + 3pt)
      // element seg_24
      line((5, 1), (6, 2), stroke: rgb("#2563eb") + 3pt)
      // element seg_27
      line((6, 2), (7, 1), stroke: rgb("#2563eb") + 3pt)
      // element seg_30
      line((7, 1), (8, 0), stroke: rgb("#2563eb") + 3pt)
      // element seg_33
      line((3, -1), (4, -2), stroke: (paint: rgb("#b65a00"), thickness: 3pt, dash: "dotted"))
      // element seg_36
      line((4, -2), (5, -3), stroke: (paint: rgb("#b65a00"), thickness: 3pt, dash: "dotted"))
      // element seg_39
      line((5, -3), (6, -4), stroke: (paint: rgb("#b65a00"), thickness: 3pt, dash: "dotted"))
      // element seg_42
      line((6, -4), (7, -3), stroke: (paint: rgb("#b65a00"), thickness: 3pt, dash: "dotted"))
      // element seg_45
      line((7, -3), (8, -2), stroke: (paint: rgb("#b65a00"), thickness: 3pt, dash: "dotted"))
      // element txt_46
      // element txt_47
    }))))
    content((-0.5, 0), text(size: 9pt, fill: rgb("#000000"), "0"))
    content((-0.5, -1), text(size: 9pt, fill: rgb("#000000"), "-1"))
  })
  ]
  
  #ubu-item(numbering("a)", 1), w: "a)")[After how many customers does the blue path reach $-1$ for the first time? Write the word of the reflected path. At what height does it end?]
  #ubu-item(numbering("a)", 2), w: "a)")[Show that the reflected path of a stuck queue always ends at height $-2$. Deduce that it contains $n - 1$ letters U and $n + 1$ letters D.]
  #ubu-item(numbering("a)", 3), w: "a)")[Conversely, take a path of $2 n$ steps, made of $n - 1$ letters U and $n + 1$ letters D. Explain why it passes through height $-1$, then why it is the reflected path of exactly one stuck queue.]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 4), w: "a)", tete: [Deduce the number of stuck queues, then that:])[$ c(n)=binom(2n, n)-binom(2n, n+1) $]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 3), w: "1)", tete: [*A formula and a probability.*])[#ubu-item(numbering("a)", 1), w: "a)", tete: [Show that $binom(2n, n+1)=display(frac(n, n+1))binom(2n, n)$. Deduce that:])[$ c(n)=frac(1, n+1)binom(2n, n) $]
  #ubu-item(numbering("a)", 2), w: "a)")[Check this formula for $n = 3$, then calculate $c(4)$, $c(5)$ and $c(6)$.]
  #ubu-item(numbering("a)", 3), w: "a)")[The customers line up at random: all the orders of U and D are equally likely. What is the probability that the queue goes through? Calculate it for $20$ customers. What happens to it as $n$ tends to $+infinity$?]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 4), w: "1)", tete: [*A relation between the Catalan numbers.* Let $c(0)=1$: an empty queue goes through. Take a queue of $2 n + 2$ customers that goes through, with $n gt.eq.slant 0$, and cut it at the *first return* to height $0$ after the start.])[#ubu-item(numbering("a)", 1), w: "a)")[Explain why this queue is written U, then X, then D, then Y, where X and Y are two queues that go through, possibly empty, and where the D is the first return to $0$.]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 2), w: "a)", tete: [Suppose that X has $2 k$ customers. How many does Y have? Deduce that:])[#align(center)[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [$c(n+1)$], [$=$], [$c(0) times c(n)$], [],
    [], [], [$+c(1) times c(n-1)$], [],
    [], [], [$+...+c(n) times c(0)$], []
  )]]
  #ubu-item(numbering("a)", 3), w: "a)")[Obtain $c(4)$ again with this relation.]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 5), w: "1)", tete: [*The same numbers elsewhere.*])[#ubu-item(numbering("a)", 1), w: "a)")[An expression made of brackets is correct if each opened bracket is closed later on, like `(())()`. The expression `())(` is not correct. Explain why there are $c(n)$ correct expressions with $n$ pairs of brackets. Write them all for $n = 3$.]
  #ubu-item(numbering("a)", 2), w: "a)")[We cut a convex polygon into triangles by drawing diagonals that do not cross inside the polygon. The vertices are numbered. Let $t(m)$ be the number of ways to cut up a polygon with $m$ sides, so $t(3)=1$. We agree that $t(2)=1$: there is nothing to cut in a line segment. By drawing, find $t(4)$ and $t(5)$.]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 3), w: "a)", tete: [Let $n$ be a non-negative integer. Fix one side of a polygon with $n + 3$ sides. When the polygon is cut up, this side belongs to only one triangle. This triangle leaves $k$ vertices on one side and $n - k$ on the other. Show that:])[#align(center)[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [$t(n+3)$], [$=$], [$t(2) times t(n+2)$], [],
    [], [], [$+t(3) times t(n+1)$], [],
    [], [], [$+...+t(n+2) times t(2)$], []
  )]
  
  Deduce that $t(n+2)=c(n)$ for every non-negative integer $n$. In how many ways can a hexagon be cut up?]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 6), w: "1)", tete: [*A program.* The function `catalan(m)` returns the list of the numbers $c(0)$, $c(1)$, …, $c(m)$, calculated with the relation of question 4). Fill in the dots, then run `catalan(10)`.])[#ubu-code(```
  def catalan(m):
      c = [1]
      for n in range(m):
          somme = 0
          for k in range(n + 1):
              somme = somme + ......
          c.append(somme)
      return c
  
  print(catalan(10))
  ```)]

]


#place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
#block(width: 100%, inset: 0pt, sticky: true, below: 0.3em)[
  #grid(
    columns: (auto, 1fr, auto),
    column-gutter: 0.5em,
    align: horizon,
    box(fill: rgb("#e8590c"), radius: 3pt, inset: (x: 6pt, y: 3pt))[#text(fill: white, weight: "bold")[6]],
    [#text(weight: "bold")[The Catalan numbers \[autonomous\]]],
    []
  )
]
#block(width: 100%, inset: 0pt, above: 0.5em)[
  #show math.equation.where(block: false): set text(top-edge: "bounds", bottom-edge: "bounds")
  #let ubu-colle() = { let m = query(selector(<ubu-coupure>).before(here())); if m.len() == 0 { return true }; let d = m.last(); let w = if page.flipped { page.height } else { page.width }; type(w) != length or d.location().position().x + 2 * d.value > w }
  #let ubu-item(num, body, w: "a)", tete: none) = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; let ligne(x) = [#h(-n)#box(width: n - 0.5em, align(end, num))#h(0.5em)#x]; pad(left: n, if tete == none { ligne(body) } else { block(sticky: ubu-colle(), ligne(tete)); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }
  #let ubu-item-bloc(num, body, w: "a)") = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; pad(left: n, { block(sticky: true, above: 0pt, below: 0pt, place(top + left, dx: -n, box(width: n - 0.5em, align(end, num)))); v(0pt, weak: true); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }
  #let ubu-replie(ligne, cols) = { let c = ligne.clusters(); let n = c.position(x => x != " "); let retrait = calc.min(n + 2, calc.quo(cols, 2)); let bornes = (); let i = 0; let place = cols; let mini = n; while c.len() - i > place { let k = place; while k > mini and c.at(i + k) != " " and c.at(i + k - 1) != " " { k -= 1 }; if k <= mini { k = place }; let fin = i + k; while fin > i and c.at(fin - 1) == " " { fin -= 1 }; bornes.push((i, fin)); i += k; while i < c.len() and c.at(i) == " " { i += 1 }; place = cols - retrait - 2; mini = 0 }; if i < c.len() { bornes.push((i, c.len())) }; (retrait, bornes) }
  #let ubu-plages(corps) = if corps.has("text") { ((corps.text, x => x),) } else if corps.has("children") { corps.children.map(ubu-plages).sum(default: ()) } else if corps.has("child") { let (f, styles) = (corps.func(), corps.styles); ubu-plages(corps.child).map(((t, g)) => (t, x => f(g(x), styles))) } else { () }
  #let ubu-tranche(plages, a, b) = { let i = 0; for (t, g) in plages { let c = t.clusters(); let (d, f) = (calc.max(a - i, 0), calc.min(b - i, c.len())); if d < f { g(c.slice(d, f).join()) }; i += c.len() } }
  #let ubu-code(it) = { show raw.line: l => if l.text.trim() == "" or l.text.len() > 4000 { l } else { box(layout(t => { if t.width.pt().is-infinite() { l } else { let cols = calc.max(8, calc.floor(t.width / measure("0" * 100).width * 100 + 0.001)); if l.text.clusters().len() <= cols { l } else { let plages = ubu-plages(l.body); if plages.map(p => p.at(0)).join() != l.text or plages.map(p => p.at(0).clusters().len()).sum() != l.text.clusters().len() { plages = ((l.text, x => x),) }; let (retrait, bornes) = ubu-replie(l.text, cols); if bornes.len() > 30 { l } else { bornes.map(((a, b)) => ubu-tranche(plages, a, b)).join([#linebreak()#(" " * retrait)#text(fill: luma(110))[↪]#(" ")]) } } } })) }; it }
  // ubumark: fin de l’en-tête
  #block(sticky: true, above: 0pt, below: 0pt)
  #v(0pt, weak: true)
  At a ticket office, admission costs €$5$. A queue of $2 n$ customers is waiting, with $n gt.eq.slant 1$: $n$ customers have a single banknote, worth €$5$, and the $n$ others have a single banknote, worth €$10$. The till is empty at the start. Each customer who pays with €$10$ must receive a €$5$ note. We write one letter per customer: U ("up") for a €$5$ note, D ("down") for a €$10$ note. We draw the path that starts at height $0$, goes up by $1$ for each U and down by $1$ for each D: the height is the number of €$5$ notes in the till. The queue *goes through* if the height is never negative; otherwise, it is *stuck*. Let $c(n)$ be the number of queues that go through. For example, $c(2)=2$: UUDD and UDUD go through, but UDDU is stuck at the third customer.
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  *The tool: reflection.* Draw the whole path of a stuck queue. Since it changes by $1$ at each step, it passes through height $-1$. Keep the beginning of the path up to its *first* visit to $-1$; in all the rest, swap the U and the D. The rest of the path is thus replaced by its mirror image in the line at height $-1$. On the figure, the queue UDDUUUDD (in blue) becomes UDDDDDUU (end in dotted orange).
  ]
  
  #import "@preview/cetz:0.3.0"
  
  #align(center)[
  #cetz.canvas({
    import cetz.draw: *
    scale(x: 0.6842, y: 0.6842)
    rect((-1, -4.5), (8.5, 2.5), stroke: none)
    // grille
    line((-1, -4.5), (-1, 2.5), stroke: 0.3pt + luma(205))
    line((0, -4.5), (0, 2.5), stroke: 0.3pt + luma(205))
    line((1, -4.5), (1, 2.5), stroke: 0.3pt + luma(205))
    line((2, -4.5), (2, 2.5), stroke: 0.3pt + luma(205))
    line((3, -4.5), (3, 2.5), stroke: 0.3pt + luma(205))
    line((4, -4.5), (4, 2.5), stroke: 0.3pt + luma(205))
    line((5, -4.5), (5, 2.5), stroke: 0.3pt + luma(205))
    line((6, -4.5), (6, 2.5), stroke: 0.3pt + luma(205))
    line((7, -4.5), (7, 2.5), stroke: 0.3pt + luma(205))
    line((8, -4.5), (8, 2.5), stroke: 0.3pt + luma(205))
    line((-1, -4), (8.5, -4), stroke: 0.3pt + luma(205))
    line((-1, -3), (8.5, -3), stroke: 0.3pt + luma(205))
    line((-1, -2), (8.5, -2), stroke: 0.3pt + luma(205))
    line((-1, -1), (8.5, -1), stroke: 0.3pt + luma(205))
    line((-1, 0), (8.5, 0), stroke: 0.3pt + luma(205))
    line((-1, 1), (8.5, 1), stroke: 0.3pt + luma(205))
    line((-1, 2), (8.5, 2), stroke: 0.3pt + luma(205))
    content((-1, 2.5), anchor: "north-west", box(width: 6.5cm, height: 4.789cm, clip: true, place(top + left, dx: -1cm, dy: -1cm, cetz.canvas({
      import cetz.draw: *
      scale(x: 0.6842, y: 0.6842)
      rect((-2.462, -5.962), (9.962, 3.962), stroke: none)
      // element seg_3
      line((0, 0), (8, 0), stroke: rgb("#000000") + 2pt)
      // element seg_6
      line((0, -1), (8, -1), stroke: rgb("#6c727e") + 2pt)
      // element seg_9
      line((0, 0), (1, 1), stroke: rgb("#2563eb") + 3pt)
      // element seg_12
      line((1, 1), (2, 0), stroke: rgb("#2563eb") + 3pt)
      // element seg_15
      line((2, 0), (3, -1), stroke: rgb("#2563eb") + 3pt)
      // element seg_18
      line((3, -1), (4, 0), stroke: rgb("#2563eb") + 3pt)
      // element seg_21
      line((4, 0), (5, 1), stroke: rgb("#2563eb") + 3pt)
      // element seg_24
      line((5, 1), (6, 2), stroke: rgb("#2563eb") + 3pt)
      // element seg_27
      line((6, 2), (7, 1), stroke: rgb("#2563eb") + 3pt)
      // element seg_30
      line((7, 1), (8, 0), stroke: rgb("#2563eb") + 3pt)
      // element seg_33
      line((3, -1), (4, -2), stroke: (paint: rgb("#b65a00"), thickness: 3pt, dash: "dotted"))
      // element seg_36
      line((4, -2), (5, -3), stroke: (paint: rgb("#b65a00"), thickness: 3pt, dash: "dotted"))
      // element seg_39
      line((5, -3), (6, -4), stroke: (paint: rgb("#b65a00"), thickness: 3pt, dash: "dotted"))
      // element seg_42
      line((6, -4), (7, -3), stroke: (paint: rgb("#b65a00"), thickness: 3pt, dash: "dotted"))
      // element seg_45
      line((7, -3), (8, -2), stroke: (paint: rgb("#b65a00"), thickness: 3pt, dash: "dotted"))
      // element txt_46
      // element txt_47
    }))))
    content((-0.5, 0), text(size: 9pt, fill: rgb("#000000"), "0"))
    content((-0.5, -1), text(size: 9pt, fill: rgb("#000000"), "-1"))
  })
  ]
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 1), w: "1)", tete: [*Counting the queues.* Write all the queues that go through for $n = 3$. Show that the path obtained from a stuck queue ends at height $-2$, and that every path of $2 n$ steps that ends at $-2$ comes from exactly one stuck queue. Deduce that:])[#align(center)[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [$c(n)$], [$=$], [$binom(2n, n)-binom(2n, n+1)$], [],
    [], [$=$], [$display(frac(1, n+1))binom(2n, n)$], []
  )]]
  #ubu-item(numbering("1)", 2), w: "1)")[*A probability.* The customers line up at random: all the orders of U and D are equally likely. Calculate the probability that the queue goes through, then its value for $20$ customers. What happens to it for a longer and longer queue?]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 3), w: "1)", tete: [*A relation.* Let $c(0)=1$: an empty queue goes through. By cutting a queue of $2 n + 2$ customers at its first return to height $0$ after the start, show that, for every non-negative integer $n$:])[#align(center)[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [$c(n+1)$], [$=$], [$c(0) times c(n)$], [],
    [], [], [$+c(1) times c(n-1)$], [],
    [], [], [$+...+c(n) times c(0)$], []
  )]]
  #ubu-item(numbering("1)", 4), w: "1)")[*Cutting up a polygon.* We cut a convex polygon into triangles by drawing diagonals that do not cross inside the polygon. The vertices are numbered. Let $t(m)$ be the number of ways to cut up a polygon with $m$ sides. Thus $t(3)=1$ and $t(4)=2$; we agree that $t(2)=1$, because there is nothing to cut in a line segment. By studying the triangle that contains a fixed side, find a relation similar to that of question 3). Deduce that $t(n+2)=c(n)$ for every non-negative integer $n$, then the number of ways to cut up a hexagon.]

]


#place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
#block(width: 100%, inset: 0pt, sticky: true, below: 0.3em)[
  #grid(
    columns: (auto, 1fr, auto),
    column-gutter: 0.5em,
    align: horizon,
    box(fill: rgb("#e8590c"), radius: 3pt, inset: (x: 6pt, y: 3pt))[#text(fill: white, weight: "bold")[7]],
    [#text(weight: "bold")[Fermat's little theorem with bead necklaces \[guided\]]],
    []
  )
]
#block(width: 100%, inset: 0pt, above: 0.5em)[
  #show math.equation.where(block: false): set text(top-edge: "bounds", bottom-edge: "bounds")
  #let ubu-colle() = { let m = query(selector(<ubu-coupure>).before(here())); if m.len() == 0 { return true }; let d = m.last(); let w = if page.flipped { page.height } else { page.width }; type(w) != length or d.location().position().x + 2 * d.value > w }
  #let ubu-item(num, body, w: "a)", tete: none) = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; let ligne(x) = [#h(-n)#box(width: n - 0.5em, align(end, num))#h(0.5em)#x]; pad(left: n, if tete == none { ligne(body) } else { block(sticky: ubu-colle(), ligne(tete)); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }
  #let ubu-item-bloc(num, body, w: "a)") = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; pad(left: n, { block(sticky: true, above: 0pt, below: 0pt, place(top + left, dx: -n, box(width: n - 0.5em, align(end, num)))); v(0pt, weak: true); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }
  #let ubu-replie(ligne, cols) = { let c = ligne.clusters(); let n = c.position(x => x != " "); let retrait = calc.min(n + 2, calc.quo(cols, 2)); let bornes = (); let i = 0; let place = cols; let mini = n; while c.len() - i > place { let k = place; while k > mini and c.at(i + k) != " " and c.at(i + k - 1) != " " { k -= 1 }; if k <= mini { k = place }; let fin = i + k; while fin > i and c.at(fin - 1) == " " { fin -= 1 }; bornes.push((i, fin)); i += k; while i < c.len() and c.at(i) == " " { i += 1 }; place = cols - retrait - 2; mini = 0 }; if i < c.len() { bornes.push((i, c.len())) }; (retrait, bornes) }
  #let ubu-plages(corps) = if corps.has("text") { ((corps.text, x => x),) } else if corps.has("children") { corps.children.map(ubu-plages).sum(default: ()) } else if corps.has("child") { let (f, styles) = (corps.func(), corps.styles); ubu-plages(corps.child).map(((t, g)) => (t, x => f(g(x), styles))) } else { () }
  #let ubu-tranche(plages, a, b) = { let i = 0; for (t, g) in plages { let c = t.clusters(); let (d, f) = (calc.max(a - i, 0), calc.min(b - i, c.len())); if d < f { g(c.slice(d, f).join()) }; i += c.len() } }
  #let ubu-code(it) = { show raw.line: l => if l.text.trim() == "" or l.text.len() > 4000 { l } else { box(layout(t => { if t.width.pt().is-infinite() { l } else { let cols = calc.max(8, calc.floor(t.width / measure("0" * 100).width * 100 + 0.001)); if l.text.clusters().len() <= cols { l } else { let plages = ubu-plages(l.body); if plages.map(p => p.at(0)).join() != l.text or plages.map(p => p.at(0).clusters().len()).sum() != l.text.clusters().len() { plages = ((l.text, x => x),) }; let (retrait, bornes) = ubu-replie(l.text, cols); if bornes.len() > 30 { l } else { bornes.map(((a, b)) => ubu-tranche(plages, a, b)).join([#linebreak()#(" " * retrait)#text(fill: luma(110))[↪]#(" ")]) } } } })) }; it }
  // ubumark: fin de l’en-tête
  #block(sticky: true, above: 0pt, below: 0pt)
  #v(0pt, weak: true)
  We take a prime number $p$ and an integer $a gt.eq.slant 1$. We owe to Pierre de Fermat, in the 17th century, a result which amounts to saying that $p$ always divides $a^p-a$. We will prove it without any calculation on powers: all we have to do is thread beads.
  
  *Rows.* We have beads of $a$ different colours, in unlimited supply. A *row* of $p$ beads is a $p$-tuple of colours. Each colour is written as a letter: BBO means two blue beads followed by one orange bead.
  
  *Shifting.* To shift a row by $1$ is to move its first bead to the end. For example, BBO becomes BOB, then OBB, then BBO again. To shift by $k$ is to do this $k$ times; shifting a row of $p$ beads by $p$ gives the original row again. The *family* of a row is the set of rows obtained by shifting it.
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  *The necklace.* We close a row to make a necklace. Two rows give the same necklace, up to a rotation, when they are in the same family. On the figure, we read clockwise. Starting from the top bead, we read BBOBO; starting from the next one, we read BOBOB, which is in the same family.
  ]
  
  #import "@preview/cetz:0.3.0"
  
  #align(center)[
  #cetz.canvas({
    import cetz.draw: *
    scale(x: 1.4773, y: 1.4773)
    rect((-2.2, -1.9), (2.2, 2.2), stroke: none)
    content((-2.2, 2.2), anchor: "north-west", box(width: 6.5cm, height: 6.057cm, clip: true, place(top + left, dx: -1cm, dy: -1cm, cetz.canvas({
      import cetz.draw: *
      scale(x: 1.4773, y: 1.4773)
      rect((-2.877, -2.577), (2.877, 2.877), stroke: none)
      // element seg_3
      line((0.291, 1.288), (1.135, 0.675), stroke: rgb("#6c727e") + 2pt)
      // element seg_6
      line((1.315, 0.121), (0.993, -0.871), stroke: rgb("#6c727e") + 2pt)
      // element seg_9
      line((0.522, -1.214), (-0.522, -1.214), stroke: rgb("#6c727e") + 2pt)
      // element seg_12
      line((-0.993, -0.871), (-1.315, 0.121), stroke: rgb("#6c727e") + 2pt)
      // element seg_15
      line((-1.135, 0.675), (-0.291, 1.288), stroke: rgb("#6c727e") + 2pt)
      // element circ_17
      circle((0, 1.5), radius: 0.36, stroke: rgb("#2563eb") + 3pt, fill: none)
      // element circ_20
      circle((1.427, 0.464), radius: 0.36, stroke: rgb("#2563eb") + 3pt, fill: none)
      // element circ_23
      circle((0.882, -1.214), radius: 0.36, stroke: rgb("#b65a00") + 3pt, fill: none)
      // element circ_26
      circle((-0.882, -1.214), radius: 0.36, stroke: rgb("#2563eb") + 3pt, fill: none)
      // element circ_29
      circle((-1.427, 0.464), radius: 0.36, stroke: rgb("#b65a00") + 3pt, fill: none)
      // element txt_18
      // element txt_21
      // element txt_24
      // element txt_27
      // element txt_30
    }))))
    content((0, 1.5), text(size: 9pt, fill: rgb("#2563eb"), "B"))
    content((1.427, 0.464), text(size: 9pt, fill: rgb("#2563eb"), "B"))
    content((0.882, -1.214), text(size: 9pt, fill: rgb("#b65a00"), "O"))
    content((-0.882, -1.214), text(size: 9pt, fill: rgb("#2563eb"), "B"))
    content((-1.427, 0.464), text(size: 9pt, fill: rgb("#b65a00"), "O"))
  })
  ]
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 1), w: "1)", tete: [*Examples.*])[#ubu-item(numbering("a)", 1), w: "a)")[Take $p = 3$ and $a = 2$ colours, B and O. Write the $8$ rows and group them by families. How many necklaces are there?]
  #ubu-item(numbering("a)", 2), w: "a)")[Now take rows of $4$ beads. Write the family of BBOO, then that of BOBO. What do you notice?]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 2), w: "1)", tete: [*The size of a family.* Let $p$ be a prime number. Take a row of $p$ beads. Let $s$ be the smallest integer, between $1$ and $p$, such that shifting by $s$ gives the original row again.])[#ubu-item(numbering("a)", 1), w: "a)")[Why does such an integer $s$ exist?]
  #ubu-item(numbering("a)", 2), w: "a)")[Write the Euclidean division of $p$ by $s$: $p=s times q+r$, with $0 lt.eq.slant r<s$. Explain why shifting by $r$ gives the original row again. Deduce that $r = 0$, then that $s = 1$ or $s = p$.]
  #ubu-item(numbering("a)", 3), w: "a)")[Show that $s = 1$ if, and only if, all the beads have the same colour. The row is then called *one-coloured*. How many rows are there in its family?]
  #ubu-item(numbering("a)", 4), w: "a)")[Suppose that $s = p$. Show that the rows obtained by shifting by $0$, $1$, $2$, …, $p - 1$ are all different. How many rows are there in the family?]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 3), w: "1)", tete: [*Fermat's little theorem.* Each row belongs to only one family, because we can go back: shifting by $k$, then by $p - k$, gives the original row again.])[#ubu-item(numbering("a)", 1), w: "a)")[How many rows are there altogether? How many rows are not one-coloured? Deduce that, if $p$ is prime, then $p$* divides *$a^p-a$.]
  #ubu-item(numbering("a)", 2), w: "a)")[Show that the number of different necklaces, up to a rotation, is $display(frac(a^p-a, p))+a$. Calculate this number for $5$ beads and $3$ colours.]
  #ubu-item(numbering("a)", 3), w: "a)")[We accept the following result: if a prime number divides a product of two integers, then it divides at least one of them. Show that, if $p$ does not divide $a$, then $p$ divides $a^(p-1)-1$.]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 4), w: "1)", tete: [*A test for prime numbers.* Let $n$ be an integer, $n gt.eq.slant 2$. We check whether $n$ divides $2^n-2$.])[#ubu-item(numbering("a)", 1), w: "a)")[What can we say if $n$ does not divide $2^n-2$? Apply this test to $n = 9$.]
  #ubu-item(numbering("a)", 2), w: "a)")[In Python, `pow(2, n, n)` returns the remainder of the Euclidean division of $2^n$ by $n$. The instruction `pow(2, 341, 341)` returns $2$. What can we deduce about $2^(341)-2$?]
  #ubu-item(numbering("a)", 3), w: "a)")[Calculate $11 times 31$. When a number passes the test, must it be prime?]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 5), w: "1)", tete: [*Counting the necklaces with a program.* In the following program, the colours are the numbers from $0$ to $a - 1$. The instruction `product(range(a), repeat=p)` runs through all the rows, and `x[k:] + x[:k]` is the row `x` shifted by `k`. The set `vues` contains the rows of the families already met.])[#ubu-item(numbering("a)", 1), w: "a)", tete: [Fill in the dots. Run `colliers(5, 3)` and compare with question 3) b).])[#ubu-code(```
  from itertools import product
  
  def colliers(p, a):
      vues = set()
      total = 0
      for x in product(range(a), repeat=p):
          if x not in vues:
              total = ............
              for k in range(p):
                  vues.add(x[k:] + x[:k])
      return total
  
  print(colliers(5, 3))
  ```)]
  #ubu-item(numbering("a)", 2), w: "a)")[Run `colliers(4, 2)`. Why does the formula of question 3) b) not give this number?]]

]


#place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
#block(width: 100%, inset: 0pt, sticky: true, below: 0.3em)[
  #grid(
    columns: (auto, 1fr, auto),
    column-gutter: 0.5em,
    align: horizon,
    box(fill: rgb("#e8590c"), radius: 3pt, inset: (x: 6pt, y: 3pt))[#text(fill: white, weight: "bold")[8]],
    [#text(weight: "bold")[Fermat's little theorem with bead necklaces \[autonomous\]]],
    []
  )
]
#block(width: 100%, inset: 0pt, above: 0.5em)[
  #show math.equation.where(block: false): set text(top-edge: "bounds", bottom-edge: "bounds")
  #let ubu-colle() = { let m = query(selector(<ubu-coupure>).before(here())); if m.len() == 0 { return true }; let d = m.last(); let w = if page.flipped { page.height } else { page.width }; type(w) != length or d.location().position().x + 2 * d.value > w }
  #let ubu-item(num, body, w: "a)", tete: none) = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; let ligne(x) = [#h(-n)#box(width: n - 0.5em, align(end, num))#h(0.5em)#x]; pad(left: n, if tete == none { ligne(body) } else { block(sticky: ubu-colle(), ligne(tete)); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }
  #let ubu-item-bloc(num, body, w: "a)") = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; pad(left: n, { block(sticky: true, above: 0pt, below: 0pt, place(top + left, dx: -n, box(width: n - 0.5em, align(end, num)))); v(0pt, weak: true); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }
  #let ubu-replie(ligne, cols) = { let c = ligne.clusters(); let n = c.position(x => x != " "); let retrait = calc.min(n + 2, calc.quo(cols, 2)); let bornes = (); let i = 0; let place = cols; let mini = n; while c.len() - i > place { let k = place; while k > mini and c.at(i + k) != " " and c.at(i + k - 1) != " " { k -= 1 }; if k <= mini { k = place }; let fin = i + k; while fin > i and c.at(fin - 1) == " " { fin -= 1 }; bornes.push((i, fin)); i += k; while i < c.len() and c.at(i) == " " { i += 1 }; place = cols - retrait - 2; mini = 0 }; if i < c.len() { bornes.push((i, c.len())) }; (retrait, bornes) }
  #let ubu-plages(corps) = if corps.has("text") { ((corps.text, x => x),) } else if corps.has("children") { corps.children.map(ubu-plages).sum(default: ()) } else if corps.has("child") { let (f, styles) = (corps.func(), corps.styles); ubu-plages(corps.child).map(((t, g)) => (t, x => f(g(x), styles))) } else { () }
  #let ubu-tranche(plages, a, b) = { let i = 0; for (t, g) in plages { let c = t.clusters(); let (d, f) = (calc.max(a - i, 0), calc.min(b - i, c.len())); if d < f { g(c.slice(d, f).join()) }; i += c.len() } }
  #let ubu-code(it) = { show raw.line: l => if l.text.trim() == "" or l.text.len() > 4000 { l } else { box(layout(t => { if t.width.pt().is-infinite() { l } else { let cols = calc.max(8, calc.floor(t.width / measure("0" * 100).width * 100 + 0.001)); if l.text.clusters().len() <= cols { l } else { let plages = ubu-plages(l.body); if plages.map(p => p.at(0)).join() != l.text or plages.map(p => p.at(0).clusters().len()).sum() != l.text.clusters().len() { plages = ((l.text, x => x),) }; let (retrait, bornes) = ubu-replie(l.text, cols); if bornes.len() > 30 { l } else { bornes.map(((a, b)) => ubu-tranche(plages, a, b)).join([#linebreak()#(" " * retrait)#text(fill: luma(110))[↪]#(" ")]) } } } })) }; it }
  // ubumark: fin de l’en-tête
  #block(sticky: true, above: 0pt, below: 0pt)
  #v(0pt, weak: true)
  We take a prime number $p$ and an integer $a gt.eq.slant 1$. We will prove that $p$ always divides $a^p-a$ by counting bead necklaces: this is *Fermat's little theorem*.
  
  *Rows and families.* We have beads of $a$ colours, in unlimited supply. A *row* of $p$ beads is a $p$-tuple of colours. Each colour is written as a letter: BBO means two blue beads followed by one orange bead. To *shift* a row by $1$ is to move its first bead to the end; to shift by $k$ is to do this $k$ times. Shifting by $p$ gives the original row again. The *family* of a row is the set of rows obtained by shifting it. For example, the family of BBO is made up of BBO, BOB and OBB.
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  *Necklaces.* We close a row to make a necklace. Two rows give the same necklace, up to a rotation, when they are in the same family. On the figure, we read BBOBO clockwise starting from the top bead, and BOBOB starting from the next one.
  ]
  
  #import "@preview/cetz:0.3.0"
  
  #align(center)[
  #cetz.canvas({
    import cetz.draw: *
    scale(x: 1.4773, y: 1.4773)
    rect((-2.2, -1.9), (2.2, 2.2), stroke: none)
    content((-2.2, 2.2), anchor: "north-west", box(width: 6.5cm, height: 6.057cm, clip: true, place(top + left, dx: -1cm, dy: -1cm, cetz.canvas({
      import cetz.draw: *
      scale(x: 1.4773, y: 1.4773)
      rect((-2.877, -2.577), (2.877, 2.877), stroke: none)
      // element seg_3
      line((0.291, 1.288), (1.135, 0.675), stroke: rgb("#6c727e") + 2pt)
      // element seg_6
      line((1.315, 0.121), (0.993, -0.871), stroke: rgb("#6c727e") + 2pt)
      // element seg_9
      line((0.522, -1.214), (-0.522, -1.214), stroke: rgb("#6c727e") + 2pt)
      // element seg_12
      line((-0.993, -0.871), (-1.315, 0.121), stroke: rgb("#6c727e") + 2pt)
      // element seg_15
      line((-1.135, 0.675), (-0.291, 1.288), stroke: rgb("#6c727e") + 2pt)
      // element circ_17
      circle((0, 1.5), radius: 0.36, stroke: rgb("#2563eb") + 3pt, fill: none)
      // element circ_20
      circle((1.427, 0.464), radius: 0.36, stroke: rgb("#2563eb") + 3pt, fill: none)
      // element circ_23
      circle((0.882, -1.214), radius: 0.36, stroke: rgb("#b65a00") + 3pt, fill: none)
      // element circ_26
      circle((-0.882, -1.214), radius: 0.36, stroke: rgb("#2563eb") + 3pt, fill: none)
      // element circ_29
      circle((-1.427, 0.464), radius: 0.36, stroke: rgb("#b65a00") + 3pt, fill: none)
      // element txt_18
      // element txt_21
      // element txt_24
      // element txt_27
      // element txt_30
    }))))
    content((0, 1.5), text(size: 9pt, fill: rgb("#2563eb"), "B"))
    content((1.427, 0.464), text(size: 9pt, fill: rgb("#2563eb"), "B"))
    content((0.882, -1.214), text(size: 9pt, fill: rgb("#b65a00"), "O"))
    content((-0.882, -1.214), text(size: 9pt, fill: rgb("#2563eb"), "B"))
    content((-1.427, 0.464), text(size: 9pt, fill: rgb("#b65a00"), "O"))
  })
  ]
  
  #ubu-item(numbering("1)", 1), w: "1)")[*The size of the families.* For rows of $4$ beads, compare the family of BBOO and that of BOBO. Now suppose that $p$ is prime. Prove that a row whose beads are not all of the same colour has a family of exactly $p$ rows. You may let $s$ be the smallest integer, between $1$ and $p$, such that shifting by $s$ gives the row again, and write the Euclidean division of $p$ by $s$.]
  #ubu-item(numbering("1)", 2), w: "1)")[*The theorem and the necklaces.* Deduce that, if $p$ is prime, then $p$ divides $a^p-a$. Express in terms of $a$ and $p$ the number of different necklaces, up to a rotation. How many necklaces of $5$ beads can be made with $3$ colours?]
  #ubu-item(numbering("1)", 3), w: "1)")[*A test for prime numbers.* Show that $9$ is not prime by calculating only the remainder of the division of $2^9-2$ by $9$. A student suggests: "If $n$ divides $2^n-2$, then $n$ is prime." In Python, `pow(2, n, n)` returns the remainder of the Euclidean division of $2^n$ by $n$. Test this suggestion with $n=341=11 times 31$, then conclude.]

]


#place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
#block(width: 100%, inset: 0pt, sticky: true, below: 0.3em)[
  #grid(
    columns: (auto, 1fr, auto),
    column-gutter: 0.5em,
    align: horizon,
    box(fill: rgb("#e8590c"), radius: 3pt, inset: (x: 6pt, y: 3pt))[#text(fill: white, weight: "bold")[9]],
    [#text(weight: "bold")[Six people: three friends or three strangers \[guided\]]],
    []
  )
]
#block(width: 100%, inset: 0pt, above: 0.5em)[
  #show math.equation.where(block: false): set text(top-edge: "bounds", bottom-edge: "bounds")
  #let ubu-colle() = { let m = query(selector(<ubu-coupure>).before(here())); if m.len() == 0 { return true }; let d = m.last(); let w = if page.flipped { page.height } else { page.width }; type(w) != length or d.location().position().x + 2 * d.value > w }
  #let ubu-item(num, body, w: "a)", tete: none) = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; let ligne(x) = [#h(-n)#box(width: n - 0.5em, align(end, num))#h(0.5em)#x]; pad(left: n, if tete == none { ligne(body) } else { block(sticky: ubu-colle(), ligne(tete)); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }
  #let ubu-item-bloc(num, body, w: "a)") = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; pad(left: n, { block(sticky: true, above: 0pt, below: 0pt, place(top + left, dx: -n, box(width: n - 0.5em, align(end, num)))); v(0pt, weak: true); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }
  #let ubu-replie(ligne, cols) = { let c = ligne.clusters(); let n = c.position(x => x != " "); let retrait = calc.min(n + 2, calc.quo(cols, 2)); let bornes = (); let i = 0; let place = cols; let mini = n; while c.len() - i > place { let k = place; while k > mini and c.at(i + k) != " " and c.at(i + k - 1) != " " { k -= 1 }; if k <= mini { k = place }; let fin = i + k; while fin > i and c.at(fin - 1) == " " { fin -= 1 }; bornes.push((i, fin)); i += k; while i < c.len() and c.at(i) == " " { i += 1 }; place = cols - retrait - 2; mini = 0 }; if i < c.len() { bornes.push((i, c.len())) }; (retrait, bornes) }
  #let ubu-plages(corps) = if corps.has("text") { ((corps.text, x => x),) } else if corps.has("children") { corps.children.map(ubu-plages).sum(default: ()) } else if corps.has("child") { let (f, styles) = (corps.func(), corps.styles); ubu-plages(corps.child).map(((t, g)) => (t, x => f(g(x), styles))) } else { () }
  #let ubu-tranche(plages, a, b) = { let i = 0; for (t, g) in plages { let c = t.clusters(); let (d, f) = (calc.max(a - i, 0), calc.min(b - i, c.len())); if d < f { g(c.slice(d, f).join()) }; i += c.len() } }
  #let ubu-code(it) = { show raw.line: l => if l.text.trim() == "" or l.text.len() > 4000 { l } else { box(layout(t => { if t.width.pt().is-infinite() { l } else { let cols = calc.max(8, calc.floor(t.width / measure("0" * 100).width * 100 + 0.001)); if l.text.clusters().len() <= cols { l } else { let plages = ubu-plages(l.body); if plages.map(p => p.at(0)).join() != l.text or plages.map(p => p.at(0).clusters().len()).sum() != l.text.clusters().len() { plages = ((l.text, x => x),) }; let (retrait, bornes) = ubu-replie(l.text, cols); if bornes.len() > 30 { l } else { bornes.map(((a, b)) => ubu-tranche(plages, a, b)).join([#linebreak()#(" " * retrait)#text(fill: luma(110))[↪]#(" ")]) } } } })) }; it }
  // ubumark: fin de l’en-tête
  #block(sticky: true, above: 0pt, below: 0pt)
  #v(0pt, weak: true)
  Six people are brought together at random. Any two people are either friends or strangers to each other. Can we be sure that among them there are three people who are all friends with one another, or three people who are all strangers to one another?
  
  *The drawing.* We represent each person by a point, and join all the points in pairs: with a solid blue line if the two people are friends, with a dotted orange line if they are strangers. Three points form a triangle. A triangle is *uniform* if its three sides have the same colour. The question becomes: is there always a uniform triangle?
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  *The pigeonhole principle.* We put objects into drawers. If $5$ objects are put into $2$ drawers, one of the drawers contains at least $3$ of them: otherwise, each would contain at most $2$, which would make at most $4$ objects. Here, the objects will be lines and the drawers will be colours.
  ]
  
  #ubu-item(numbering("1)", 1), w: "1)", tete: [*With six people.* Choose one of the six people and call this person A.])[#ubu-item(numbering("a)", 1), w: "a)")[How many lines start from A? Show that at least three of these lines have the same colour.]
  #ubu-item(numbering("a)", 2), w: "a)")[Suppose that three of these lines are blue and join A to three people X, Y and Z. What happens if one of the three lines of the triangle XYZ is blue? What if none of them is blue?]
  #ubu-item(numbering("a)", 3), w: "a)")[Conclude for six people, without forgetting the other colour.]]
  #ubu-item(numbering("1)", 2), w: "1)")[*With five people.* Place five points at the vertices of a regular pentagon. Colour the $5$ sides blue and the $5$ diagonals orange. Show that no triangle is uniform. Is the result of question 1) still true with five people?]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 3), w: "1)", tete: [*Counting better.* Let us return to six people. We will show that there are always at least *two* uniform triangles. Two lines of different colours starting from the same point are called a *two-coloured angle*.])[#ubu-item(numbering("a)", 1), w: "a)")[How many triangles are there altogether? How many two-coloured angles are there in a uniform triangle? In a triangle that is not uniform?]
  #ubu-item(numbering("a)", 2), w: "a)")[From one of the points start $b$ blue lines and $5 - b$ orange lines. Show that there are $b ( 5 - b )$ two-coloured angles at this point, and that this number is less than or equal to $6$.]
  #ubu-item(numbering("a)", 3), w: "a)")[Deduce that there are at most $36$ two-coloured angles altogether, then at most $18$ triangles that are not uniform. Conclude.]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 4), w: "a)", tete: [How many ways are there to colour the lines joining six points? The following program tries them all and looks for the smallest number of uniform triangles. The colours are coded $0$ and $1$, the people are numbered from $0$ to $5$, and `lien[i, j]` is the colour of the line between `i` and `j`. Fill in the dots, then run the program.])[#ubu-code(```
  from itertools import combinations
  from itertools import product
  
  traits = list(combinations(range(6), 2))
  triangles = list(combinations(range(6), 3))
  minimum = 20
  for couleurs in product([0, 1], repeat=15):
      lien = dict(zip(traits, couleurs))
      unis = 0
      for i, j, k in triangles:
          x = lien[i, j]
          y = lien[i, k]
          z = ............
          if x == y and y == z:
              unis = unis + 1
      if unis < minimum:
          minimum = ......
  print(minimum)
  ```)]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 4), w: "1)", tete: [*With ten people.* We want to show that, among ten people, there are always three people who are all friends with one another, or *four* people who are all strangers to one another. Choose a person A.])[#ubu-item(numbering("a)", 1), w: "a)")[Show that, among the others, A has at least $4$ friends or at least $6$ strangers.]
  #ubu-item(numbering("a)", 2), w: "a)")[Suppose that A has four friends. Conclude in this case, depending on whether two of these four people are friends or not.]
  #ubu-item(numbering("a)", 3), w: "a)")[Suppose that A has six strangers. Conclude using question 1).]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 5), w: "1)", tete: [*Three kinds of links.* Seventeen people are brought together. Any two people are friends, colleagues or strangers: we now use three colours, for example blue, orange and grey.])[#ubu-item(numbering("a)", 1), w: "a)")[Choose a person A. Show that at least $6$ of the lines starting from A have the same colour.]
  #ubu-item(numbering("a)", 2), w: "a)")[By studying the lines that join these six people to one another, show that there is always a uniform triangle.]]
  #ubu-item(numbering("1)", 6), w: "1)")[*Proving with the help of chance.* We now try to avoid uniform groups. Is there a gathering of $100$ people that contains neither $10$ people who are all friends with one another, nor $10$ people who are all strangers to one another? For each pair of people, we choose the colour of the line by tossing a coin; the coin is fair and the tosses are independent. A group of $10$ people is *uniform* if all the lines joining these people have the same colour.
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  #emph[A tool.]; For two events $E$ and $F$, $P(E union F)=P(E)+P(F)-P(E sect F)$, so $P(E union F) lt.eq.slant P(E)+P(F)$. By adding the events one by one, we obtain the same thing for several events: the probability that at least one of them occurs is less than or equal to the sum of their probabilities.
  ]
  
  #ubu-item(numbering("a)", 1), w: "a)")[Choose a group of $10$ people. How many lines join these people to one another? Show that the probability that this group is uniform is $display(frac(1, 2^(44)))$.]
  #ubu-item(numbering("a)", 2), w: "a)")[We are given $binom(100, 10)=17 thin 310 thin 309 thin 456 thin 440$. Show that the probability that at least one group is uniform is less than $0.99$.]
  #ubu-item(numbering("a)", 3), w: "a)")[Deduce that the required gathering exists. Have we found an example?]]

]


#place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
#block(width: 100%, inset: 0pt, sticky: true, below: 0.3em)[
  #grid(
    columns: (auto, 1fr, auto),
    column-gutter: 0.5em,
    align: horizon,
    box(fill: rgb("#e8590c"), radius: 3pt, inset: (x: 6pt, y: 3pt))[#text(fill: white, weight: "bold")[10]],
    [#text(weight: "bold")[Six people: three friends or three strangers \[autonomous\]]],
    []
  )
]
#block(width: 100%, inset: 0pt, above: 0.5em)[
  #show math.equation.where(block: false): set text(top-edge: "bounds", bottom-edge: "bounds")
  #let ubu-colle() = { let m = query(selector(<ubu-coupure>).before(here())); if m.len() == 0 { return true }; let d = m.last(); let w = if page.flipped { page.height } else { page.width }; type(w) != length or d.location().position().x + 2 * d.value > w }
  #let ubu-item(num, body, w: "a)", tete: none) = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; let ligne(x) = [#h(-n)#box(width: n - 0.5em, align(end, num))#h(0.5em)#x]; pad(left: n, if tete == none { ligne(body) } else { block(sticky: ubu-colle(), ligne(tete)); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }
  #let ubu-item-bloc(num, body, w: "a)") = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; pad(left: n, { block(sticky: true, above: 0pt, below: 0pt, place(top + left, dx: -n, box(width: n - 0.5em, align(end, num)))); v(0pt, weak: true); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }
  #let ubu-replie(ligne, cols) = { let c = ligne.clusters(); let n = c.position(x => x != " "); let retrait = calc.min(n + 2, calc.quo(cols, 2)); let bornes = (); let i = 0; let place = cols; let mini = n; while c.len() - i > place { let k = place; while k > mini and c.at(i + k) != " " and c.at(i + k - 1) != " " { k -= 1 }; if k <= mini { k = place }; let fin = i + k; while fin > i and c.at(fin - 1) == " " { fin -= 1 }; bornes.push((i, fin)); i += k; while i < c.len() and c.at(i) == " " { i += 1 }; place = cols - retrait - 2; mini = 0 }; if i < c.len() { bornes.push((i, c.len())) }; (retrait, bornes) }
  #let ubu-plages(corps) = if corps.has("text") { ((corps.text, x => x),) } else if corps.has("children") { corps.children.map(ubu-plages).sum(default: ()) } else if corps.has("child") { let (f, styles) = (corps.func(), corps.styles); ubu-plages(corps.child).map(((t, g)) => (t, x => f(g(x), styles))) } else { () }
  #let ubu-tranche(plages, a, b) = { let i = 0; for (t, g) in plages { let c = t.clusters(); let (d, f) = (calc.max(a - i, 0), calc.min(b - i, c.len())); if d < f { g(c.slice(d, f).join()) }; i += c.len() } }
  #let ubu-code(it) = { show raw.line: l => if l.text.trim() == "" or l.text.len() > 4000 { l } else { box(layout(t => { if t.width.pt().is-infinite() { l } else { let cols = calc.max(8, calc.floor(t.width / measure("0" * 100).width * 100 + 0.001)); if l.text.clusters().len() <= cols { l } else { let plages = ubu-plages(l.body); if plages.map(p => p.at(0)).join() != l.text or plages.map(p => p.at(0).clusters().len()).sum() != l.text.clusters().len() { plages = ((l.text, x => x),) }; let (retrait, bornes) = ubu-replie(l.text, cols); if bornes.len() > 30 { l } else { bornes.map(((a, b)) => ubu-tranche(plages, a, b)).join([#linebreak()#(" " * retrait)#text(fill: luma(110))[↪]#(" ")]) } } } })) }; it }
  // ubumark: fin de l’en-tête
  #block(sticky: true, above: 0pt, below: 0pt)
  #v(0pt, weak: true)
  Six people are brought together. Any two people are either friends or strangers to each other. Can we be sure that among them there are three people who are all friends with one another, or three people who are all strangers to one another?
  
  *The drawing.* We represent each person by a point, and join all the points in pairs: with a solid blue line if the two people are friends, with a dotted orange line if they are strangers. A group of people is *uniform* if all the lines joining them have the same colour. So we are looking for a uniform group of three people.
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  *The pigeonhole principle.* We put objects into drawers. If $5$ objects are put into $2$ drawers, one of the drawers contains at least $3$ of them: otherwise, each would contain at most $2$, which would make at most $4$ objects. Here, the objects will be the lines starting from one person, and the drawers will be the two colours.
  ]
  
  #ubu-item(numbering("1)", 1), w: "1)")[*Six people.* Prove that, among six people, there is always a uniform group of three people. You may choose one person and study the lines that start from there.]
  #ubu-item(numbering("1)", 2), w: "1)")[*Five people.* Find a colouring for five people in which no group of three people is uniform. You may place the points at the vertices of a pentagon.]
  #ubu-item(numbering("1)", 3), w: "1)")[*Ten people.* Prove that, among ten people, there are always three people who are all friends with one another, or *four* people who are all strangers to one another. You may show that each person has at least $4$ friends or at least $6$ strangers among the others.]
  #ubu-item(numbering("1)", 4), w: "1)")[*Proving with the help of chance.* We are now looking for a gathering of $100$ people in which no group of $10$ people is uniform. For each pair of people, we choose the colour of the line by tossing a coin; the coin is fair and the tosses are independent.
  
  #emph[A tool.]; For two events $E$ and $F$, $P(E union F)=P(E)+P(F)-P(E sect F)$, so $P(E union F) lt.eq.slant P(E)+P(F)$. By adding the events one by one, we find that the probability that at least one of several events occurs is less than or equal to the sum of their probabilities. For example, if three events each have probability $0.2$, at least one of them occurs with a probability of at most $0.6$.
  
  Calculate the probability that a given group of $10$ people is uniform. We are given $binom(100, 10)=17 thin 310 thin 309 thin 456 thin 440$. Deduce that such a gathering exists. Have we found an example?]

]



