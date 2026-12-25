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
    #block(width: 100%, fill: rgb("#228b22"), inset: 10pt, below: 0.6em)[
      #align(center)[#text(size: 1.4em, weight: "bold", fill: white)[SOLUTIONS]]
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

// Corrigé (numéros sur carré ambre)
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
#[
// <polices-du-corrige>
#set text(font: "Shantell Sans", weight: "light")
#show math.equation: set text(font: "Chiphre Math")
// </polices-du-corrige>
#block(width: 100%, fill: rgb("#f0f0f0"), inset: 10pt, radius: 4pt, above: 0.5em)[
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
  #context block(width: 100%, sticky: ubu-colle())[
  Counting the tubs directly is difficult, because the repetitions get in the way. The idea is to encode each tub as a word using two different letters: counting these words comes down to choosing positions.
  ]
  
  #ubu-item-bloc(numbering("1)", 1), w: "1)")[#ubu-item(numbering("a)", 1), w: "a)")[A triple of flavours is a $3$-tuple of elements of a set with $5$ elements. By the multiplication principle, there are $5^3=125$ of them.]
  #ubu-item(numbering("a)", 2), w: "a)")[The student's result is $display(frac(125, 3!))=display(frac(125, 6)) approx 20.83$. *A number of tubs is an integer*, so this result is wrong.]
  #ubu-item(numbering("a)", 3), w: "a)")[For flavours $1$, $2$ and $3$, we count the permutations of three distinct flavours: $3! =6$* triples*. For two scoops of flavour $1$ and one of flavour $2$, we only choose the position of flavour $2$: $3$* triples*. For three scoops of flavour $1$: *only *$1$* triple*.
  
  Dividing by $6$ would be right if every tub came from $6$ triples. *This is not the case for the tubs where a flavour is repeated.*]]
  #ubu-item-bloc(numbering("1)", 2), w: "1)")[#ubu-item(numbering("a)", 1), w: "a)")[The word BSBSBBS begins with a bar: no scoop of flavour $1$. We then read one scoop of flavour $2$, one of flavour $3$, none of flavour $4$, one of flavour $5$. This is the tub *"flavours *$2$*, *$3$* and *$5$*"*.
  
  For three scoops of flavour $4$, we go past three containers, take three scoops, then move on to the last container: *BBBSSSB*.]
  #ubu-item(numbering("a)", 2), w: "a)")[A tub is known as soon as we know the number of scoops of each flavour. These five numbers give exactly one word: we write as many S as there are scoops of flavour $1$, a bar, then do the same for the following flavours. This word contains $3$ letters S and $4$ letters B.
  
  Conversely, in such a word, the $4$ bars mark out $5$ zones, one for each flavour. The number of S in each zone gives the tub. The correspondence therefore works in both directions: there are as many tubs as words.
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  Such a word has $7$ letters. It is determined by the positions of its $3$ letters S, that is by a combination of $3$ positions chosen from $7$:
  ]
  
  $ binom(7, 3)=frac(7 times 6 times 5, 3 times 2 times 1)=35 $
  
  *We can order *$35$* different tubs.*]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 3), w: "a)", tete: [We separate three disjoint cases. By the addition principle, we add the three numbers: $10+20+5=35$. We do obtain the same result.])[#ubu-item([•], w: "•")[Three different flavours: a combination of $3$ flavours chosen from $5$, that is $binom(5, 3)=10$ tubs.]
  #ubu-item([•], w: "•")[Exactly two flavours: we choose the one that is taken twice ($5$ choices), then the other one ($4$ choices), that is $20$ tubs.]
  #ubu-item([•], w: "•")[Only one flavour: $5$ tubs.]]]
  #ubu-item-bloc(numbering("1)", 3), w: "1)")[#ubu-item(numbering("a)", 1), w: "a)")[We write one letter S per object, so $k$ letters S. To separate $n$ kinds, we need $n - 1$ bars. The word therefore has $n + k - 1$ letters.
  
  As in question 2) b), the choices correspond exactly to these words, and each word is determined by the positions of its $k$ letters S among the $n + k - 1$ positions. *The number of choices is *$binom(n+k-1, k)$*.*]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 2), w: "a)", tete: [A domino is a choice of $k = 2$ numbers from $n = 7$ (the numbers from $0$ to $6$), with repetition allowed, without order. The number of dominoes is:])[$ binom(8, 2)=frac(8 times 7, 2)=28 $
  
  *The set contains *$28$* dominoes.*]
  #ubu-item(numbering("a)", 3), w: "a)")[The sweets are identical: a way of sharing them is known as soon as we know how many each child receives. These four numbers are non-negative integers whose sum is $10$. Conversely, each solution $(x_1 thin ;x_2 thin ;x_3 thin ;x_4)$ describes a way of sharing. So there are as many ways of sharing as solutions.
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  Each sweet "chooses" a child: we make $k = 10$ choices from $n = 4$ children, with repetition and without order. The number of ways is:
  ]
  
  $ binom(13, 10)=binom(13, 3)=frac(13 times 12 times 11, 6)=286 $
  
  *There are *$286$* ways to share out the sweets.*]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 4), w: "a)", tete: [We first give one sweet to each child: there is only one way to do this, since the sweets are identical. There remain $6$ sweets to be shared out freely among $4$ children. With $n = 4$ and $k = 6$:])[$ binom(9, 6)=binom(9, 3)=frac(9 times 8 times 7, 6)=84 $
  
  *There are *$84$* ways in which each child receives at least one sweet.*]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item-bloc(numbering("1)", 4), w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", tete: [A result is a choice of $k = 3$ numbers from $n = 6$, with repetition allowed, without order. The number of results is:])[$ binom(8, 3)=frac(8 times 7 times 6, 6)=56 $]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 2), w: "a)", tete: [With three colours, the sample space is the set of triples of numbers from $1$ to $6$: there are $6^3=216$* of them, all equally likely*, because the dice are fair and independent. We count the favourable triples.])[#ubu-item([•], w: "•")[Three $1$s: only one triple, so a probability of $display(frac(1, 216))$.]
  #ubu-item([•], w: "•")[Two $1$s and one $2$: the $2$ can be on any one of the three dice, so $display(frac(3, 216))=display(frac(1, 72))$.]
  #ubu-item([•], w: "•")[One $1$, one $2$ and one $3$: $3! =6$ triples, so $display(frac(6, 216))=display(frac(1, 36))$.]]
  #ubu-item(numbering("a)", 3), w: "a)")[There are indeed $56$ results, but *they are not equally likely*: we have just seen that "$1$, $2$, $3$" is six times as likely as "$1$, $1$, $1$". We may divide by the number of results only if they all have the same probability. Combinations with repetition count results; they do not give probabilities directly.]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item-bloc(numbering("1)", 5), w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", tete: [We add $0$, $1$ and $2$:])[#ubu-item([•], w: "•")[$(1 thin ;1 thin ;3)$ gives $(1 thin ;2 thin ;5)$;]
  #ubu-item([•], w: "•")[$(2 thin ;4 thin ;4)$ gives $(2 thin ;5 thin ;6)$;]
  #ubu-item([•], w: "•")[$(5 thin ;5 thin ;5)$ gives $(5 thin ;6 thin ;7)$.]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 2), w: "a)", tete: [For $i$ from $1$ to $k - 1$:])[#align(center)[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [$b_(i+1)-b_i$], [$=$], [$(a_(i+1)+i)-(a_i+i-1)$], [],
    [], [$=$], [$a_(i+1)-a_i+1$], []
  )]
  
  Since $a_(i+1) gt.eq.slant a_i$, this difference is greater than or equal to $1$: *the numbers *$b_i$* are in strictly increasing order*.
  
  The smallest is $b_1=a_1 gt.eq.slant 1$. The largest is $b_k=a_k+k-1 lt.eq.slant n+k-1$. *So they all lie between *$1$* and *$n + k - 1$*.*]
  #ubu-item(numbering("a)", 3), w: "a)")[If such a list exists, it satisfies $a_i=b_i-i+1$ for every $i$: so there is at most one. Let us check that this formula works.
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  The $b_i$ are integers and $b_(i+1)>b_i$, so $b_(i+1) gt.eq.slant b_i+1$. Then:
  ]
  
  $ a_(i+1)-a_i=b_(i+1)-b_i-1 gt.eq.slant 0 $
  
  So the $a_i$ are in increasing order. Moreover, $a_1=b_1 gt.eq.slant 1$ and $a_k=b_k-k+1 lt.eq.slant n$: all the $a_i$ lie between $1$ and $n$.
  
  So there are as many choices of $k$ objects as strictly increasing lists of $k$ integers lying between $1$ and $n + k - 1$. Making such a list amounts to choosing $k$ distinct integers from $n + k - 1$, without order, since there is only one way to arrange them. *We obtain *$binom(n+k-1, k)$* again.*]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item-bloc(numbering("1)", 6), w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", tete: [The second number is at least equal to the first, and the third at least equal to the second.])[#ubu-code(```
  total = 0
  for p1 in range(1, 6):
      for p2 in range(p1, 6):
          for p3 in range(p2, 6):
              total = total + 1
  print(total)
  ```)
  
  The program displays $35$: this is the number of tubs found in question 2).]
  #ubu-item(numbering("a)", 2), w: "a)")[A die gives a number from $1$ to $6$: we replace the three `6` by `7`, because `range(1, 7)` stops at $6$. The program then displays $56$.]]
]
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
#[
// <polices-du-corrige>
#set text(font: "Shantell Sans", weight: "light")
#show math.equation: set text(font: "Chiphre Math")
// </polices-du-corrige>
#block(width: 100%, fill: rgb("#f0f0f0"), inset: 10pt, radius: 4pt, above: 0.5em)[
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
  #context block(width: 100%, sticky: ubu-colle())[
  Each choice is encoded as a word made of stars and bars. Counting these words comes down to choosing the positions of the stars.
  ]
  
  #ubu-item(numbering("1)", 1), w: "1)")[*The mistake.* The student's calculation gives $display(frac(125, 6)) approx 20.83$, which is not an integer: this is impossible. Dividing by $3! =6$ would be right if every tub came from $6$ triples. This is true for three different flavours. But a tub with two scoops of one flavour and one of another comes from only $3$ triples (we choose the position of the single scoop), and a tub with only one flavour comes from only one triple.
  
  *The *$35$* tubs.* A tub is known as soon as we know the number of scoops of each flavour. So it gives exactly one word, with $3$ letters S and $4$ letters B, because $4$ bars are needed to separate $5$ flavours. Conversely, in such a word, the bars mark out $5$ zones, and the number of S in each zone gives the tub. So there are as many tubs as words.
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  A word of $7$ letters is determined by the positions of its $3$ letters S, that is by a combination of $3$ positions chosen from $7$:
  ]
  
  $ binom(7, 3)=frac(7 times 6 times 5, 6)=35 $
  
  *There are *$35$* tubs.* Check: $binom(5, 3)=10$ tubs with three flavours, $5 times 4=20$ with two flavours and $5$ with only one flavour, which does make $35$ in total.
  
  *The general case.* To choose $k$ objects from $n$ kinds, we write one star per object, so $k$ letters S, and one bar between two neighbouring kinds, so $n - 1$ letters B. For the same reason, the choices correspond exactly to the words of $n + k - 1$ letters that contain $k$ letters S. We choose the $k$ positions of the S among the $n + k - 1$ positions. *There are *$binom(n+k-1, k)$* choices.*]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 2), w: "1)", tete: [The sweets are identical: a way of sharing them is known as soon as we know how many each child receives. Each sweet "chooses" a child, with repetition and without order: $n = 4$ and $k = 10$.])[$ binom(13, 10)=binom(13, 3)=frac(13 times 12 times 11, 6)=286 $
  
  *There are *$286$* ways to share them out.*
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  If each child must receive at least one sweet, we first give one to each of them, which can be done in only one way. There remain $6$ sweets to be shared out freely: $n = 4$ and $k = 6$.
  ]
  
  $ binom(9, 6)=binom(9, 3)=frac(9 times 8 times 7, 6)=84 $
  
  *There are then *$84$* ways.*]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 3), w: "1)", tete: [A result is a choice of $k = 3$ numbers from $n = 6$, with repetition and without order. The number of results is:])[$ binom(8, 3)=frac(8 times 7 times 6, 6)=56 $
  
  *There are *$56$* possible results, but they are not equally likely*: so the student is not allowed to divide $1$ by $56$.
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  To get equally likely outcomes, imagine that the dice have three different colours. The sample space is the set of the $6^3=216$ triples of numbers from $1$ to $6$, which are equally likely because the dice are fair and independent. Getting one $1$, one $2$ and one $3$ corresponds to the $3! =6$ permutations of these three numbers:
  ]
  
  $ frac(6, 216)=frac(1, 36) $
  
  *The probability is *$display(frac(1, 36))$*.* Getting three $1$s corresponds to only one triple, so to the probability $display(frac(1, 216))$: *it is six times less likely*.]
]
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
#[
// <polices-du-corrige>
#set text(font: "Shantell Sans", weight: "light")
#show math.equation: set text(font: "Chiphre Math")
// </polices-du-corrige>
#block(width: 100%, fill: rgb("#f0f0f0"), inset: 10pt, radius: 4pt, above: 0.5em)[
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
  #context block(width: 100%, sticky: ubu-colle())[
  We count everything, then correct what has been counted too many times, then correct the correction, and so on. The inclusion–exclusion principle says that these corrections end up giving exactly the right number.
  ]
  
  #ubu-item-bloc(numbering("1)", 1), w: "1)")[#ubu-item(numbering("a)", 1), w: "a)")[In the sum $|A|+|B|$, an element that belongs to only one of the two sets is counted once. An element of $A sect B$ is counted twice. By subtracting $|A sect B|$, each element of the union is counted exactly once: $|A union B|=|A|+|B|-|A sect B|$.]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 2), w: "a)", tete: [We apply the formula to the two sets $A union B$ and $C$:])[#align(center)[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [$|A union B union C|$], [$=$], [$|A union B|+|C|$], [],
    [], [], [$-|(A union B) sect C|$], []
  )]
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  The set $(A union B) sect C$ is the union of $A sect C$ and $B sect C$. The intersection of these two sets is $A sect B sect C$. So:
  ]
  
  #align(center)[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [$|(A union B) sect C|$], [$=$], [$|A sect C|+|B sect C|$], [],
    [], [], [$-|A sect B sect C|$], []
  )]
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  We substitute, with $|A union B|=|A|+|B|-|A sect B|$. Subtracting the last equality changes its signs:
  ]
  
  #align(center)[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [$|A union B union C|$], [$=$], [$|A|+|B|+|C|$], [],
    [], [], [$-|A sect B|-|A sect C|-|B sect C|$], [],
    [], [], [$+|A sect B sect C|$], []
  )]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 3), w: "a)", tete: [The number of multiples of $2$ from $1$ to $1 thin 000$ is the integer part of $display(frac(1 thin 000, 2))$. We do the same for the others.])[#table(
    columns: 4,
    align: (left, left, left, left),
    table.header([*Multiples of*], [*$2$*], [*$3$*], [*$5$*]),
    [Number], [$500$], [$333$], [$200$]
  )
  
  #table(
    columns: 5,
    align: (left, left, left, left, left),
    table.header([*Multiples of*], [*$6$*], [*$10$*], [*$15$*], [*$30$*]),
    [Number], [$166$], [$100$], [$66$], [$33$]
  )
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  The formula gives:
  ]
  
  #align(center)[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [$|A union B union C|$], [$=$], [$500+333+200$], [],
    [], [], [$-166-100-66+33$], [],
    [], [$=$], [$734$], []
  )]
  
  $734$* integers are multiples of *$2$*, of *$3$* or of *$5$*.* There remain $1 thin 000-734=266$: $266$* integers are not multiples of any of the three.*]]
  #ubu-item-bloc(numbering("1)", 2), w: "1)")[#ubu-item(numbering("a)", 1), w: "a)")[The element $x$ belongs to $3$ sets, so it is counted $3$ times in the single sets. It belongs to an intersection of two sets when these two sets are chosen from those $3$: this makes $binom(3, 2)=3$ intersections. It belongs to only one intersection of three sets, and to no intersection of four sets or more.
  
  The overall count is $3 - 3 + 1 = 1$: $x$* is counted exactly once*.]
  #ubu-item(numbering("a)", 2), w: "a)")[The element $x$ belongs to the intersection of $k$ sets if, and only if, these $k$ sets are chosen from the $r$ sets that contain it. So there are $binom(r, k)$ intersections of $k$ sets that contain $x$, and none if $k > r$. The formula adds these numbers when $k$ is odd and subtracts them when $k$ is even. *The overall count is indeed *$binom(r, 1)-binom(r, 2)+binom(r, 3)-...plus.minus binom(r, r)$*.*]
  #ubu-item(numbering("a)", 3), w: "a)")[Changing the presence of $s$ increases or decreases the number of elements by $1$. So a subset with an even number of elements is associated with a subset with an odd number of elements, and vice versa.
  
  Moreover, if we change the presence of $s$ twice, we return to the subset we started from. The subsets are therefore grouped in pairs, each made of one subset with an even number of elements and one with an odd number of elements. *There are as many subsets with an even number of elements as with an odd number of elements.*]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 4), w: "a)", tete: [The set $S$ has $binom(r, k)$ subsets with $k$ elements. By question 2) c), the sum of these numbers for even $k$ is equal to their sum for odd $k$:])[$ binom(r, 0)+binom(r, 2)+...=binom(r, 1)+binom(r, 3)+... $
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  We move all the terms on the left, except the first, to the right-hand side:
  ]
  
  $ binom(r, 0)=binom(r, 1)-binom(r, 2)+binom(r, 3)-...plus.minus binom(r, r) $
  
  But $binom(r, 0)=1$: $x$* is counted exactly once*.
  
  This result is true for each element of the union. An element that is in none of the sets is never counted. *The total is therefore the number of elements of the union: the inclusion–exclusion principle is proved.*]]
  #ubu-item-bloc(numbering("1)", 3), w: "1)")[#ubu-item(numbering("a)", 1), w: "a)")[For each of the $5$ presents, we choose the child who receives it. A distribution is a $5$-tuple of elements of a set with $3$ elements: there are $3^5=243$ of them.]
  #ubu-item(numbering("a)", 2), w: "a)")[If child $1$ receives nothing, each present goes to one of the $2$ others: $|A_1|=2^5=32$. If children $1$ and $2$ receive nothing, all the presents go to child $3$: $|A_1 sect A_2|=1$. The presents have to be given to someone: $|A_1 sect A_2 sect A_3|=0$.]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 3), w: "a)", tete: [The three children play the same role: the three sets have $32$ elements each, and the three intersections of two sets have $1$ each. The number of distributions in which at least one child receives nothing is:])[$ |A_1 union A_2 union A_3|=3 times 32-3 times 1+0=93 $
  
  The other distributions are suitable: $243-93=150$. *There are *$150$* distributions in which each child receives at least one present.*]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 4), w: "a)", tete: [There are $4^6=4 thin 096$ distributions altogether. If $k$ chosen children receive nothing, each present goes to one of the $4 - k$ others: there are $(4-k)^6$ distributions. These $k$ children can be chosen in $binom(4, k)$ ways, that is in $4$, $6$, $4$ and $1$ ways for $k$ equal to $1$, $2$, $3$ and $4$. The number of distributions in which at least one child receives nothing is:])[#align(center)[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [], [], [$4 times 3^6-6 times 2^6+4 times 1^6-0$], [],
    [], [$=$], [$2 thin 916-384+4$], [],
    [], [$=$], [$2 thin 536$], []
  )]
  
  Since $4 thin 096-2 thin 536=1 thin 560$, *there are *$1 thin 560$* distributions in which each child receives at least one present*.]]
  #ubu-item-bloc(numbering("1)", 4), w: "1)")[#ubu-item(numbering("a)", 1), w: "a)")[The sample space is the set of $10$-tuples of integers from $1$ to $6$. It contains $6^(10)=60 thin 466 thin 176$* outcomes*, which are equally likely because the die is fair and the rolls are independent.]
  #ubu-item(numbering("a)", 2), w: "a)")[At each roll, there remain $6 - k$ possible faces. *There are *$(6-k)^(10)$* outcomes* that contain none of the $k$ chosen faces.]
  #ubu-item(numbering("a)", 3), w: "a)")[For each face $j$, let $B_j$ be the set of outcomes in which face $j$ does not appear. We want the number of outcomes that are in none of the sets $B_1$, …, $B_6$.
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  There are $binom(6, k)$ ways to choose $k$ faces, so $binom(6, k)$ intersections of $k$ sets, each of which has $(6-k)^(10)$ elements. The coefficients are $6$, $15$, $20$, $15$, $6$ and $1$. By the inclusion–exclusion principle, the number of elements of the union is:
  ]
  
  #align(center)[#grid(
    columns: (auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, left + horizon),
    [$$], [$6 times 5^(10)-15 times 4^(10)+20 times 3^(10)$],
    [$$], [$-15 times 2^(10)+6 times 1^(10)-0$]
  )]
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  We subtract this number from $6^(10)$:
  ]
  
  #align(center)[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [], [], [$6^(10)-6 times 5^(10)+15 times 4^(10)$], [],
    [], [], [$-20 times 3^(10)+15 times 2^(10)-6$], [],
    [], [$=$], [$16 thin 435 thin 440$], []
  )]
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  The outcomes are equally likely. The required probability is therefore:
  ]
  
  $ frac(16 thin 435 thin 440, 60 thin 466 thin 176) approx 0.272 $
  
  *With ten rolls, there is only about a *$27$*% chance of seeing all six faces.*]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item-bloc(numbering("1)", 5), w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", tete: [As in question 4), with $m$ rolls, the term of rank $k$ is $binom(6, k)(6-k)^m$. The term of rank $0$ is $6^m$, the total number of outcomes.])[#ubu-code(```
  from math import comb
  
  def proba(m):
      total = 0
      for k in range(0, 7):
          signe = (-1) ** k
          nombre = comb(6, k) * (6 - k) ** m
          total = total + signe * nombre
      return total / 6 ** m
  
  m = 6
  while proba(m) <= 0.5:
      m = m + 1
  print(m, proba(m))
  ```)]
  #ubu-item(numbering("a)", 2), w: "a)")[The program displays $13$ and a probability of about $0.514$. For $12$ rolls, the probability is only about $0.438$. *It takes *$13$* rolls to have more than one chance in two of seeing all six faces.*]]
]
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
#[
// <polices-du-corrige>
#set text(font: "Shantell Sans", weight: "light")
#show math.equation: set text(font: "Chiphre Math")
// </polices-du-corrige>
#block(width: 100%, fill: rgb("#f0f0f0"), inset: 10pt, radius: 4pt, above: 0.5em)[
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
  #context block(width: 100%, sticky: ubu-colle())[
  We count everything, then correct the repetitions, then correct the correction, and so on. We have to prove that these corrections give exactly the right number, then use them.
  ]
  
  #ubu-item(numbering("1)", 1), w: "1)", tete: [*The formula.* We apply the formula for two sets to $A union B$ and $C$:])[#align(center)[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [$|A union B union C|$], [$=$], [$|A union B|+|C|$], [],
    [], [], [$-|(A union B) sect C|$], []
  )]
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  The set $(A union B) sect C$ is the union of $A sect C$ and $B sect C$, whose intersection is $A sect B sect C$. So:
  ]
  
  #align(center)[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [$|(A union B) sect C|$], [$=$], [$|A sect C|+|B sect C|$], [],
    [], [], [$-|A sect B sect C|$], []
  )]
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  We substitute, with $|A union B|=|A|+|B|-|A sect B|$:
  ]
  
  #align(center)[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [$|A union B union C|$], [$=$], [$|A|+|B|+|C|$], [],
    [], [], [$-|A sect B|-|A sect C|-|B sect C|$], [],
    [], [], [$+|A sect B sect C|$], []
  )]
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  *The integers from *$1$* to *$1 thin 000$*.* Let $A$, $B$ and $C$ be the sets of multiples of $2$, of $3$ and of $5$. The number of multiples of $2$ is the integer part of $display(frac(1 thin 000, 2))$, and similarly for the others. We obtain $500$, $333$ and $200$ elements, then $166$ multiples of $6$, $100$ multiples of $10$, $66$ multiples of $15$ and $33$ multiples of $30$.
  ]
  
  #align(center)[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [$|A union B union C|$], [$=$], [$500+333+200$], [],
    [], [], [$-166-100-66+33$], [],
    [], [$=$], [$734$], []
  )]
  
  But $1 thin 000-734=266$. $266$* integers are not multiples of any of the three numbers.*]
  #ubu-item(numbering("1)", 2), w: "1)")[*As many even subsets as odd subsets.* Removing or adding $s$ changes the number of elements by $1$: a subset with an even number of elements is associated with a subset with an odd number of elements, and vice versa. If we do it again, we return to the subset we started from. The subsets of $S$ are therefore grouped in pairs, each made of one subset with an even number of elements and one with an odd number of elements. *There are as many of each kind.*
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  Since $S$ has $binom(r, k)$ subsets with $k$ elements:
  ]
  
  $ binom(r, 0)+binom(r, 2)+...=binom(r, 1)+binom(r, 3)+... $
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  *The inclusion–exclusion principle.* Let $x$ be an element of the union, which belongs to exactly $r$ sets, with $r gt.eq.slant 1$. It belongs to the intersection of $k$ sets if, and only if, these $k$ sets are chosen from the $r$ sets that contain it: this makes $binom(r, k)$ intersections, and none if $k > r$. The formula adds these numbers if $k$ is odd, and subtracts them if $k$ is even. The total count for the element $x$ is therefore:
  ]
  
  $ binom(r, 1)-binom(r, 2)+binom(r, 3)-...plus.minus binom(r, r) $
  
  By the previous equality, in which we move all the terms on the left except the first to the right-hand side, this number is equal to $binom(r, 0)=1$. *Each element of the union is counted exactly once*, and an element that is in none of the sets is never counted. The total is therefore the number of elements of the union.]
  #ubu-item(numbering("1)", 3), w: "1)")[*Five presents, three children.* A distribution is a $5$-tuple: for each present, we choose the child who receives it. There are $3^5=243$ of them altogether. Let $A_i$ be the set of distributions in which child $i$ receives nothing.
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  If one given child receives nothing, each present goes to one of the two others: $2^5=32$ distributions. If two given children receive nothing, everything goes to the third: $1$ distribution. It is impossible for all three children to receive nothing. So:
  ]
  
  $ |A_1 union A_2 union A_3|=3 times 32-3 times 1+0=93 $
  
  Since $243-93=150$, *there are *$150$* suitable distributions*.
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  *Six presents, four children.* There are $4^6=4 thin 096$ distributions altogether. We choose $k$ children who receive nothing in $binom(4, k)$ ways, and there are then $(4-k)^6$ distributions. The number of distributions in which at least one child receives nothing is:
  ]
  
  #align(center)[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [], [], [$4 times 3^6-6 times 2^6+4 times 1^6-0$], [],
    [], [$=$], [$2 thin 916-384+4$], [],
    [], [$=$], [$2 thin 536$], []
  )]
  
  Since $4 thin 096-2 thin 536=1 thin 560$, *there are *$1 thin 560$* suitable distributions*.]
  #ubu-item(numbering("1)", 4), w: "1)")[*Ten rolls.* The sample space is the set of $10$-tuples of integers from $1$ to $6$: it has $6^(10)=60 thin 466 thin 176$ outcomes, which are equally likely because the die is fair and the rolls are independent. For each face $j$, let $B_j$ be the set of outcomes in which face $j$ does not appear.
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  We choose $k$ faces in $binom(6, k)$ ways, and $(6-k)^(10)$ outcomes contain none of these faces. By the inclusion–exclusion principle, the number of elements of the union of the sets $B_j$ is:
  ]
  
  #align(center)[#grid(
    columns: (auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, left + horizon),
    [$$], [$6 times 5^(10)-15 times 4^(10)+20 times 3^(10)$],
    [$$], [$-15 times 2^(10)+6 times 1^(10)-0$]
  )]
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  We subtract this number from $6^(10)$ to obtain the outcomes in which all six faces appear:
  ]
  
  #align(center)[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [], [], [$6^(10)-6 times 5^(10)+15 times 4^(10)$], [],
    [], [], [$-20 times 3^(10)+15 times 2^(10)-6$], [],
    [], [$=$], [$16 thin 435 thin 440$], []
  )]
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  The required probability is therefore:
  ]
  
  $ frac(16 thin 435 thin 440, 60 thin 466 thin 176) approx 0.272 $
  
  *There is about a *$27$*% chance of seeing all six faces in ten rolls.*
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  *The number of rolls.* For $m$ rolls, we replace the exponent $10$ by $m$. The following program looks for the first suitable $m$; `comb(6, k)` returns $binom(6, k)$.
  ]
  
  #ubu-code(```
  from math import comb
  
  def proba(m):
      total = 0
      for k in range(0, 7):
          signe = (-1) ** k
          nombre = comb(6, k) * (6 - k) ** m
          total = total + signe * nombre
      return total / 6 ** m
  
  m = 6
  while proba(m) <= 0.5:
      m = m + 1
  print(m, proba(m))
  ```)
  
  The probability is about $0.438$ for $12$ rolls and $0.514$ for $13$ rolls. *It takes *$13$* rolls.*]
]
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
#[
// <polices-du-corrige>
#set text(font: "Shantell Sans", weight: "light")
#show math.equation: set text(font: "Chiphre Math")
// </polices-du-corrige>
#block(width: 100%, fill: rgb("#f0f0f0"), inset: 10pt, radius: 4pt, above: 0.5em)[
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
  #context block(width: 100%, sticky: ubu-colle())[
  Counting the queues that go through directly is difficult. The idea is to count the stuck queues, by using a reflection to turn them into paths that are easy to count.
  ]
  
  #ubu-item-bloc(numbering("1)", 1), w: "1)")[#ubu-item(numbering("a)", 1), w: "a)")[For UUDD, the heights are $1$, $2$, $1$, $0$: they are never negative. For UDDU, the heights are $1$, $0$, $-1$, $0$: the third customer pays with €$10$ when there is no €$5$ note left in the till. *The queue UUDD goes through, the queue UDDU is stuck.*]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 2), w: "a)", tete: [A queue that goes through begins with U and ends with D.])[#ubu-item([•], w: "•")[For $n = 1$: UD, so $c(1)=1$.]
  #ubu-item([•], w: "•")[For $n = 2$: UUDD and UDUD, so $c(2)=2$.]
  #ubu-item([•], w: "•")[For $n = 3$: UUUDDD, UUDUDD, UUDDUD, UDUUDD and UDUDUD, so $c(3)=5$.]]
  #ubu-item(numbering("a)", 3), w: "a)")[A queue is a word of $2 n$ letters, determined by the positions of its $n$ letters U. Choosing these positions means choosing a combination of $n$ positions from $2 n$. *So there are *$binom(2n, n)$* queues.*]]
  #ubu-item-bloc(numbering("1)", 2), w: "1)")[#ubu-item(numbering("a)", 1), w: "a)")[The heights of the blue path are $1$, $0$, $-1$, …: it reaches $-1$ *after *$3$* customers*. We keep UDD and swap the letters of the rest, UUUDD, which becomes DDDUU. *The reflected path is UDDDDDUU, and it ends at height *$-2$*.*]
  #ubu-item(numbering("a)", 2), w: "a)")[A stuck queue contains as many U as D, so its path ends at height $0$. After the first visit to $-1$, it goes up by $1$ overall, from $-1$ to $0$. Once the letters have been swapped, the rest goes down by $1$ overall: it goes from $-1$ to $-2$. *The reflected path ends at height *$-2$*.*
  
  It has $2 n$ steps. To end at $-2$, it must contain two more D than U. So it contains $n - 1$* letters U and *$n + 1$* letters D*, because the sum of these two numbers is $2 n$ and their difference is $2$.]
  #ubu-item(numbering("a)", 3), w: "a)")[This path starts at height $0$ and ends at height $n - 1 - ( n + 1 ) = -2$. It changes by $1$ at each step: to go from $0$ to $-2$, *it must pass through *$-1$.
  
  We keep the beginning up to the first visit to $-1$ and swap U and D in the rest. The rest went from $-1$ to $-2$; it now goes from $-1$ to $0$. We obtain a path that ends at $0$, so a queue with as many U as D. It is stuck, since it passes through $-1$.
  
  The beginning has not changed, so the first visit to $-1$ is in the same place. Swapping the letters twice gives the original letters again: the reflected path of this queue is indeed the chosen path. It is the only possible queue, because the same swap recovers it from its reflected path. *So each path of this type comes from exactly one stuck queue.*]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 4), w: "a)", tete: [There are as many stuck queues as words made of $n - 1$ letters U and $n + 1$ letters D. Such a word is determined by the positions of its $n + 1$ letters D among $2 n$. *So there are *$binom(2n, n+1)$* stuck queues.* The queues that go through are all the others:])[$ c(n)=binom(2n, n)-binom(2n, n+1) $]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item-bloc(numbering("1)", 3), w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", tete: [We use $(n+1)! =(n+1) times n!$ and $(n-1)! =display(frac(n!, n))$:])[#align(center)[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [$binom(2n, n+1)$], [$=$], [$display(frac((2n)!, (n+1)! thin (n-1)!))$], [],
    [], [$=$], [$display(frac(n, n+1)) times display(frac((2n)!, n! thin n!))$], [],
    [], [$=$], [$display(frac(n, n+1))binom(2n, n)$], []
  )]
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  We substitute this result and take out the common factor $binom(2n, n)$:
  ]
  
  #align(center)[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [$c(n)$], [$=$], [$(1-display(frac(n, n+1)))binom(2n, n)$], [],
    [], [$=$], [$display(frac(1, n+1))binom(2n, n)$], []
  )]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 2), w: "a)", tete: [For $n = 3$, $display(frac(1, 4))binom(6, 3)=display(frac(20, 4))=5$: this is indeed the number of queues in the list. Then:])[#align(center)[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [$c(4)$], [$=$], [$display(frac(1, 5))binom(8, 4)=display(frac(70, 5))=14$], [],
    [$c(5)$], [$=$], [$display(frac(1, 6))binom(10, 5)=display(frac(252, 6))=42$], [],
    [$c(6)$], [$=$], [$display(frac(1, 7))binom(12, 6)=display(frac(924, 7))=132$], []
  )]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 3), w: "a)", tete: [The sample space is the set of the $binom(2n, n)$ queues, which are equally likely; $c(n)$ of them go through. The probability is therefore:])[$ frac(c(n), binom(2n, n))=frac(1, n+1) $
  
  For $20$ customers, $n = 10$: $16 thin 796$ queues go through out of $184 thin 756$, and *the probability is *$display(frac(1, 11)) approx 0.091$.
  
  As $n$ tends to $+infinity$, $display(frac(1, n+1))$ tends to $0$. *The longer the queue, the more likely the cashier is to get stuck.*]]
  #ubu-item-bloc(numbering("1)", 4), w: "1)")[#ubu-item(numbering("a)", 1), w: "a)")[The queue goes through, so it begins with U: the path is at height $1$. It ends at height $0$, so it returns there at least once; the letter that brings it back to $0$ for the first time is a D. Let X be the part between this first U and this D, and Y the part after this D.
  
  The part X starts at height $1$, ends at height $1$ and never goes below $1$, because there is no earlier return to $0$. Seen from height $1$, it is the path of a queue that goes through. The part Y starts at $0$, ends at $0$ and is never negative: it is also a queue that goes through. *The queue is indeed written U, X, D, Y.*]
  #ubu-item(numbering("a)", 2), w: "a)")[There are $2 n + 2$ customers altogether, including the first U and the D of the first return. So there remain $2 n + 2 - 2 - 2 k = 2 ( n - k )$ customers: *Y has *$2 ( n - k )$* customers*, and $k$ can take all the integer values from $0$ to $n$.
  
  Conversely, if X and Y are two queues that go through, the queue U, X, D, Y goes through, and its first return to $0$ is this D. For a fixed $k$, we choose X in $c(k)$ ways, then Y in $c(n-k)$ ways: by the multiplication principle, there are $c(k) times c(n-k)$ queues.
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  The cases $k = 0$, $k = 1$, …, $k = n$ are disjoint. By the addition principle, we add these numbers:
  ]
  
  #align(center)[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [$c(n+1)$], [$=$], [$c(0) times c(n)$], [],
    [], [], [$+c(1) times c(n-1)$], [],
    [], [], [$+...+c(n) times c(0)$], []
  )]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 3), w: "a)", tete: [With $n = 3$:])[#align(center)[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [$c(4)$], [$=$], [$1 times 5+1 times 2+2 times 1+5 times 1$], [],
    [], [$=$], [$5+2+2+5$], [],
    [], [$=$], [$14$], []
  )]]]
  #ubu-item-bloc(numbering("1)", 5), w: "1)")[#ubu-item(numbering("a)", 1), w: "a)")[We replace each opening bracket by U and each closing bracket by D. The height is then the number of opened brackets that have not yet been closed. The expression is correct when this number is never negative and ends at $0$: this is exactly the condition for a queue that goes through. *So there are *$c(n)$* correct expressions.*
  
  For $n = 3$, we translate the five queues: `((()))`, `(()())`, `(())()`, `()(())` and `()()()`.]
  #ubu-item(numbering("a)", 2), w: "a)")[A quadrilateral is cut up by drawing one of its two diagonals: $t(4)=2$. A pentagon is cut into $3$ triangles, with $2$ diagonals that do not cross inside it. Two such diagonals must start from the same vertex, and there are $5$ vertices: $t(5)=5$.]
  #ubu-item(numbering("a)", 3), w: "a)")[The fixed side has two ends. There remain $n + 1$ vertices, one of which is the third vertex of the triangle. The $n$ others lie on either side of the triangle: $k$ on one side, $n - k$ on the other, with $k$ from $0$ to $n$.
  
  On the first side, we still have to cut up the polygon formed by these $k$ vertices and $2$ vertices of the triangle: it has $k + 2$ sides, so there are $t(k+2)$ ways. (For $k = 0$, it is a line segment, a side of the polygon: the convention $t(2)=1$ is suitable.) On the other side, there are similarly $t(n-k+2)$ ways. By the multiplication principle, there are $t(k+2) times t(n-k+2)$ ways for a fixed $k$.
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  Each value of $k$ corresponds to a different third vertex, so these cases are disjoint. We add them, for $k$ from $0$ to $n$:
  ]
  
  #align(center)[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [$t(n+3)$], [$=$], [$t(2) times t(n+2)$], [],
    [], [], [$+t(3) times t(n+1)$], [],
    [], [], [$+...+t(n+2) times t(2)$], []
  )]
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  Let $s(n)=t(n+2)$. Then $s(0)=1=c(0)$, and the relation is written:
  ]
  
  #align(center)[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [$s(n+1)$], [$=$], [$s(0) times s(n)$], [],
    [], [], [$+s(1) times s(n-1)$], [],
    [], [], [$+...+s(n) times s(0)$], []
  )]
  
  This is the relation of question 4). It calculates each term from all the previous ones: the two sequences have the same first term, so the same second term, then the same third term, and so on. *For every non-negative integer *$n$*, *$t(n+2)=c(n)$*.*
  
  For a hexagon, $t(6)=c(4)=14$: *there are *$14$* ways to cut it up*.]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 6), w: "1)", tete: [At each step, we add the product $c(k) times c(n-k)$.])[#ubu-code(```
  def catalan(m):
      c = [1]
      for n in range(m):
          somme = 0
          for k in range(n + 1):
              somme = somme + c[k] * c[n - k]
          c.append(somme)
      return c
  
  print(catalan(10))
  ```)
  
  The program displays the numbers $1$, $1$, $2$, $5$, $14$, $42$, $132$, $429$, $1 thin 430$, $4 thin 862$ and $16 thin 796$. *We find the values of question 3) again*, including $c(10)=16 thin 796$.]
]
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
#[
// <polices-du-corrige>
#set text(font: "Shantell Sans", weight: "light")
#show math.equation: set text(font: "Chiphre Math")
// </polices-du-corrige>
#block(width: 100%, fill: rgb("#f0f0f0"), inset: 10pt, radius: 4pt, above: 0.5em)[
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
  #context block(width: 100%, sticky: ubu-colle())[
  We count the stuck queues rather than those that go through: the reflection turns them into paths that are easy to count.
  ]
  
  #ubu-item(numbering("1)", 1), w: "1)")[*The list.* For $n = 3$, the queues that go through are UUUDDD, UUDUDD, UUDDUD, UDUUDD and UDUDUD: *there are *$5$* of them*.
  
  *From a stuck queue to a path that ends at *$-2$*.* A stuck queue contains as many U as D: its path ends at height $0$. After the first visit to $-1$, it goes up by $1$ overall. Once the letters have been swapped, this part goes down by $1$ overall: *the new path ends at *$-2$.
  
  *The way back.* Take a path of $2 n$ steps that ends at $-2$. It starts at $0$ and changes by $1$ at each step, so it passes through $-1$. We keep the beginning up to the first visit to $-1$ and swap the letters of the rest, which now goes from $-1$ to $0$. We obtain a queue with as many U as D, which is stuck because it passes through $-1$. The first visit to $-1$ has not moved, and swapping the letters twice gives the original letters again. So the reflection of this queue is indeed the chosen path, and it is the only possible queue. *The stuck queues correspond exactly to the paths that end at *$-2$*.*
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  *The numbers.* A path of $2 n$ steps that ends at $-2$ contains two more D than U: $n + 1$ letters D and $n - 1$ letters U. It is determined by the positions of its D, so there are $binom(2n, n+1)$ stuck queues. Altogether, a queue is determined by the positions of its $n$ letters U: there are $binom(2n, n)$ of them. So:
  ]
  
  $ c(n)=binom(2n, n)-binom(2n, n+1) $
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  With $(n+1)! =(n+1) times n!$ and $(n-1)! =display(frac(n!, n))$:
  ]
  
  #align(center)[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [$binom(2n, n+1)$], [$=$], [$display(frac((2n)!, (n+1)! thin (n-1)!))$], [],
    [], [$=$], [$display(frac(n, n+1))binom(2n, n)$], []
  )]
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  We take out the common factor $binom(2n, n)$:
  ]
  
  #align(center)[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [$c(n)$], [$=$], [$(1-display(frac(n, n+1)))binom(2n, n)$], [],
    [], [$=$], [$display(frac(1, n+1))binom(2n, n)$], []
  )]
  
  For $n = 3$, we find $display(frac(20, 4))=5$ again.]
  #ubu-item(numbering("1)", 2), w: "1)")[The sample space is the set of the $binom(2n, n)$ queues, which are equally likely, and $c(n)$ of them go through. *So the probability that the queue goes through is *$display(frac(1, n+1))$*.*
  
  For $20$ customers, $n = 10$: *the probability is *$display(frac(1, 11)) approx 0.091$ ($16 thin 796$ queues out of $184 thin 756$). As $n$ tends to $+infinity$, it *tends to *$0$: a long queue almost always gets stuck.]
  #ubu-item(numbering("1)", 3), w: "1)")[A queue of $2 n + 2$ customers that goes through begins with U and returns to height $0$ at least once, at the end. The letter of the first return is a D. Let X be the part between this first U and this D, and Y the part after this D.
  
  The part X goes from height $1$ to height $1$ without going below $1$, otherwise there would be an earlier return: seen from height $1$, it is a queue that goes through. The part Y goes from $0$ to $0$ without being negative: it is also a queue that goes through. Conversely, if X and Y are two queues that go through, the queue U, X, D, Y goes through, and its first return to $0$ is this D.
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  If X has $2 k$ customers, Y has $2 n + 2 - 2 - 2 k = 2 ( n - k )$, with $k$ from $0$ to $n$. By the multiplication principle, there are $c(k) times c(n-k)$ queues for a fixed $k$. These cases are disjoint. By the addition principle:
  ]
  
  #align(center)[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [$c(n+1)$], [$=$], [$c(0) times c(n)$], [],
    [], [], [$+c(1) times c(n-1)$], [],
    [], [], [$+...+c(n) times c(0)$], []
  )]]
  #ubu-item(numbering("1)", 4), w: "1)")[Take a polygon with $n + 3$ sides and fix one side. When the polygon is cut up, this side belongs to only one triangle, whose third vertex is one of the $n + 1$ other vertices. There remain $n$ vertices, lying on either side of the triangle: $k$ on one side, $n - k$ on the other, with $k$ from $0$ to $n$.
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  On the first side, we still have to cut up a polygon formed by these $k$ vertices and $2$ vertices of the triangle: it has $k + 2$ sides. (For $k = 0$, it is a line segment, and $t(2)=1$ is suitable.) On the other side, there remains a polygon with $n - k + 2$ sides. So there are $t(k+2) times t(n-k+2)$ ways for a fixed $k$. Each value of $k$ corresponds to a different third vertex: the cases are disjoint, so we add them.
  ]
  
  #align(center)[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [$t(n+3)$], [$=$], [$t(2) times t(n+2)$], [],
    [], [], [$+t(3) times t(n+1)$], [],
    [], [], [$+...+t(n+2) times t(2)$], []
  )]
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  Let $s(n)=t(n+2)$. Then $s(0)=1=c(0)$, and the relation is written:
  ]
  
  #align(center)[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [$s(n+1)$], [$=$], [$s(0) times s(n)$], [],
    [], [], [$+s(1) times s(n-1)$], [],
    [], [], [$+...+s(n) times s(0)$], []
  )]
  
  This is the relation of question 3). It calculates each term from all the previous ones, and the two sequences have the same first term: so they are equal. *For every non-negative integer *$n$*, *$t(n+2)=c(n)$*.*
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  For a hexagon:
  ]
  
  $ t(6)=c(4)=frac(1, 5)binom(8, 4)=frac(70, 5)=14 $
  
  *There are *$14$* ways to cut up a hexagon.*]
]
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
#[
// <polices-du-corrige>
#set text(font: "Shantell Sans", weight: "light")
#show math.equation: set text(font: "Chiphre Math")
// </polices-du-corrige>
#block(width: 100%, fill: rgb("#f0f0f0"), inset: 10pt, radius: 4pt, above: 0.5em)[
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
  #context block(width: 100%, sticky: ubu-colle())[
  We sort the rows into families. If all the families, except those of the one-coloured rows, have exactly $p$ rows, then the number of rows that are not one-coloured is a multiple of $p$.
  ]
  
  #ubu-item-bloc(numbering("1)", 1), w: "1)")[#ubu-item(numbering("a)", 1), w: "a)")[The one-coloured rows BBB and OOO each form a family with only one row. The six others are grouped into two families of three rows: BBO, BOB, OBB on the one hand, and OOB, OBO, BOO on the other hand. *There are *$4$* families, so *$4$* necklaces.*]
  #ubu-item(numbering("a)", 2), w: "a)")[The family of BBOO is BBOO, BOOB, OOBB, OBBO: it contains $4$ rows. Shifting BOBO gives OBOB, then BOBO again: its family contains only $2$ rows.
  
  *So families of rows that are not one-coloured can have different sizes.* Indeed, there are $2^4-2=14$ rows of $4$ beads that are not one-coloured, and $14$ is not a multiple of $4$. Note that $4$ is not prime.]]
  #ubu-item-bloc(numbering("1)", 2), w: "1)")[#ubu-item(numbering("a)", 1), w: "a)")[Shifting by $p$ gives the original row again. So there is at least one suitable integer between $1$ and $p$, and we take the smallest.]
  #ubu-item(numbering("a)", 2), w: "a)")[Shifting by $s$ does not change the row. Repeating it $q$ times still does not change it: shifting by $s times q$ gives the original row again. But shifting by $p$ is shifting by $s times q$, then by $r$. Shifting by $p$ gives the original row again, so *shifting by *$r$* does too*.
  
  If $r$ were not zero, it would be a suitable integer between $1$ and $s - 1$, so smaller than $s$. This is impossible, because $s$ is the smallest. *So *$r = 0$*.*
  
  Thus $p=s times q$: $s$ is a divisor of $p$. Since $p$ is prime, $s = 1$* or *$s = p$.]
  #ubu-item(numbering("a)", 3), w: "a)")[If $s = 1$, shifting by $1$ does not change the row. So the first bead has the same colour as the second, the second the same as the third, and so on: all the beads have the same colour. Conversely, shifting a one-coloured row does not change it, so $s = 1$.
  
  *The family of a one-coloured row contains only one row.*]
  #ubu-item(numbering("a)", 4), w: "a)")[Suppose that shifting by $i$ and by $j$ gives the same row, with $0 lt.eq.slant i<j lt.eq.slant p-1$. We shift these two equal rows by a further $p - i$. The first has been shifted by $p$ altogether: it is the original row. The second has been shifted by $p + ( j - i )$ altogether, that is by $j - i$, since shifting by $p$ changes nothing.
  
  So shifting by $j - i$ gives the original row again, with $1 lt.eq.slant j-i<p$. This is impossible, because $p$ is the smallest suitable integer. So the $p$ rows are all different.
  
  Shifting by $p$ or more gives no new row. *The family contains exactly *$p$* rows.*]]
  #ubu-item-bloc(numbering("1)", 3), w: "1)")[#ubu-item(numbering("a)", 1), w: "a)")[A row is a $p$-tuple of elements of a set with $a$ elements: *there are *$a^p$* rows*. Among them, $a$ are one-coloured, one for each colour: *so *$a^p-a$* of them are not one-coloured*.
  
  These $a^p-a$ rows are divided into families with no common element, because each row belongs to only one family. By question 2), each of these families contains exactly $p$ rows. The number $a^p-a$ is therefore $p$ times the number of these families: $p$* divides *$a^p-a$. This is Fermat's little theorem.]
  #ubu-item(numbering("a)", 2), w: "a)")[A necklace corresponds to a family. There are $a$ families of one-coloured rows, and $display(frac(a^p-a, p))$ families of $p$ rows. *So the number of necklaces is *$display(frac(a^p-a, p))+a$*.*
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  For $p = 5$ and $a = 3$:
  ]
  
  $ frac(3^5-3, 5)+3=frac(240, 5)+3=48+3=51 $
  
  *There are *$51$* necklaces of *$5$* beads with *$3$* colours.*]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 3), w: "a)", tete: [We take out the common factor $a$:])[$ a^p-a=a times (a^(p-1)-1) $
  
  The prime number $p$ divides this product. So it divides $a$ or $a^(p-1)-1$. Since it does not divide $a$, *it divides *$a^(p-1)-1$.]]
  #ubu-item-bloc(numbering("1)", 4), w: "1)")[#ubu-item(numbering("a)", 1), w: "a)")[If $n$ were prime, it would divide $2^n-2$, by question 3) a) with $a = 2$. So, *if *$n$* does not divide *$2^n-2$*, then *$n$* is not prime*.
  
  For $n = 9$, $2^9-2=510$ and $510=9 times 56+6$. The remainder is not zero, so $9$ does not divide $510$: $9$* is not prime*. We have shown this without looking for a divisor.]
  #ubu-item(numbering("a)", 2), w: "a)")[The remainder of $2^(341)$ in the division by $341$ is $2$. So there is an integer $q$ such that $2^(341)=341 times q+2$, and $2^(341)-2=341 times q$. *The number *$341$* divides *$2^(341)-2$*: it passes the test.*]
  #ubu-item(numbering("a)", 3), w: "a)")[We calculate $11 times 31=341$: the number $341$ is not prime, and yet it passes the test. *A number that passes the test is not necessarily prime*: the converse of the theorem is false.
  
  The test is never wrong when it answers "not prime", but it does not allow us to answer "prime".]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item-bloc(numbering("1)", 5), w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", tete: [Each time we meet a row that is in none of the families already seen, we count one more necklace, then we record all the rows of its family.])[#ubu-code(```
  from itertools import product
  
  def colliers(p, a):
      vues = set()
      total = 0
      for x in product(range(a), repeat=p):
          if x not in vues:
              total = total + 1
              for k in range(p):
                  vues.add(x[k:] + x[:k])
      return total
  
  print(colliers(5, 3))
  ```)
  
  The program displays $51$, as in question 3) b).]
  #ubu-item(numbering("a)", 2), w: "a)")[The instruction `colliers(4, 2)` returns $6$. The formula would give $display(frac(14, 4))+2=5.5$, which is not even an integer. It does not apply, because $4$* is not prime*: the family of BOBO has only $2$ rows, not $4$.]]
]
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
#[
// <polices-du-corrige>
#set text(font: "Shantell Sans", weight: "light")
#show math.equation: set text(font: "Chiphre Math")
// </polices-du-corrige>
#block(width: 100%, fill: rgb("#f0f0f0"), inset: 10pt, radius: 4pt, above: 0.5em)[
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
  #context block(width: 100%, sticky: ubu-colle())[
  We sort the rows into families. When $p$ is prime, all the families have $p$ rows, except those of the rows with only one colour: this is what gives the divisibility.
  ]
  
  #ubu-item(numbering("1)", 1), w: "1)")[*With *$4$* beads.* The family of BBOO is BBOO, BOOB, OOBB, OBBO: it has $4$ rows. That of BOBO is BOBO, OBOB: *it has only *$2$. The number $4$ is not prime.
  
  *With *$p$* prime.* The integer $s$ exists, because shifting by $p$ gives the row again. We write $p=s times q+r$, with $0 lt.eq.slant r<s$. Shifting by $s$ does not change the row, so shifting by $s times q$ does not either. Shifting by $p$ is shifting by $s times q$, then by $r$: since shifting by $p$ gives the row again, so does shifting by $r$. If $r$ were not zero, it would be smaller than $s$ and it would be suitable, which is impossible. So $r = 0$, and $s$ divides $p$. Since $p$ is prime, $s = 1$ or $s = p$.
  
  If $s = 1$, each bead has the same colour as the next one: all the beads have the same colour. So, for a row that has at least two colours, we have $s = p$.
  
  Let us show that shifting by $0$, $1$, …, $p - 1$ then gives rows that are all different. Suppose that shifting by $i$ and by $j$ gives the same row, with $0 lt.eq.slant i<j lt.eq.slant p-1$. We shift these two rows by a further $p - i$: the first becomes the original row again, and the second is the original row shifted by $p + ( j - i )$, so by $j - i$. Shifting by $j - i$ would thus give the row again, with $1 lt.eq.slant j-i<p$: this is impossible, since $s = p$.
  
  Shifting by $p$ or more gives nothing new. *The family contains exactly *$p$* rows.*]
  #ubu-item(numbering("1)", 2), w: "1)")[*The theorem.* There are $a^p$ rows, of which $a$ have only one colour. There remain $a^p-a$. We can always go back (shifting by $k$, then by $p - k$, gives the row again), so each row belongs to only one family. The $a^p-a$ rows are thus divided into families of $p$ rows, with no common element. *So *$p$* divides *$a^p-a$*.*
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  *The necklaces.* A necklace corresponds to a family. There are $a$ families with one row and $display(frac(a^p-a, p))$ families with $p$ rows. *The number of necklaces is *$display(frac(a^p-a, p))+a$*.* For $p = 5$ and $a = 3$:
  ]
  
  $ frac(3^5-3, 5)+3=frac(240, 5)+3=48+3=51 $
  
  *We can make *$51$* necklaces.*]
  #ubu-item(numbering("1)", 3), w: "1)")[*The number *$9$*.* If $9$ were prime, it would divide $2^9-2$, by question 2) with $a = 2$. But $2^9-2=510=9 times 56+6$: the remainder is $6$, it is not zero. *So *$9$* is not prime.*
  
  *The student's suggestion.* This is the converse of the theorem. The instruction `pow(2, 341, 341)` returns $2$: there is an integer $q$ such that $2^(341)=341 times q+2$, so $341$ divides $2^(341)-2$. And yet $341=11 times 31$ is not prime. *The suggestion is false*: this test can prove that a number is not prime, but not that it is prime.]
]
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
#[
// <polices-du-corrige>
#set text(font: "Shantell Sans", weight: "light")
#show math.equation: set text(font: "Chiphre Math")
// </polices-du-corrige>
#block(width: 100%, fill: rgb("#f0f0f0"), inset: 10pt, radius: 4pt, above: 0.5em)[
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
  #context block(width: 100%, sticky: ubu-colle())[
  We start from a single person and look at all the lines that start from there: since there are only two colours, one of them comes up often. This is enough to conclude.
  ]
  
  #ubu-item-bloc(numbering("1)", 1), w: "1)")[#ubu-item(numbering("a)", 1), w: "a)")[$5$* lines* start from A, one to each of the other people. These $5$ lines are sorted into $2$ colours. By the pigeonhole principle, *at least *$3$* lines have the same colour*.]
  #ubu-item(numbering("a)", 2), w: "a)")[If one of the lines of the triangle XYZ is blue, for example the one joining X and Y, then the three lines between A, X and Y are blue: *the triangle AXY is uniform*, and these three people are all friends with one another.
  
  If none of these lines is blue, all three are orange: *the triangle XYZ is uniform*, and these three people are all strangers to one another.]
  #ubu-item(numbering("a)", 3), w: "a)")[If the three lines of the same colour are orange, the reasoning is the same with the two colours swapped. In every case, there is a uniform triangle. *Among six people, there are always three who are all friends with one another, or three who are all strangers to one another.*]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 2), w: "1)", tete: [Here is the required colouring.])[#import "@preview/cetz:0.3.0"
  
  #align(center)[
  #cetz.canvas({
    import cetz.draw: *
    scale(x: 1.3542, y: 1.3542)
    rect((-2.4, -2.1), (2.4, 2.4), stroke: none)
    content((-2.4, 2.4), anchor: "north-west", box(width: 6.5cm, height: 6.094cm, clip: true, place(top + left, dx: -1cm, dy: -1cm, cetz.canvas({
      import cetz.draw: *
      scale(x: 1.3542, y: 1.3542)
      rect((-3.138, -2.838), (3.138, 3.138), stroke: none)
      // element seg_6
      line((0, 2), (1.902, 0.618), stroke: rgb("#2563eb") + 2pt)
      // element seg_7
      line((1.902, 0.618), (1.176, -1.618), stroke: rgb("#2563eb") + 2pt)
      // element seg_8
      line((1.176, -1.618), (-1.176, -1.618), stroke: rgb("#2563eb") + 2pt)
      // element seg_9
      line((-1.176, -1.618), (-1.902, 0.618), stroke: rgb("#2563eb") + 2pt)
      // element seg_10
      line((-1.902, 0.618), (0, 2), stroke: rgb("#2563eb") + 2pt)
      // element seg_11
      line((0, 2), (1.176, -1.618), stroke: (paint: rgb("#b65a00"), thickness: 2pt, dash: "dotted"))
      // element seg_12
      line((1.176, -1.618), (-1.902, 0.618), stroke: (paint: rgb("#b65a00"), thickness: 2pt, dash: "dotted"))
      // element seg_13
      line((-1.902, 0.618), (1.902, 0.618), stroke: (paint: rgb("#b65a00"), thickness: 2pt, dash: "dotted"))
      // element seg_14
      line((1.902, 0.618), (-1.176, -1.618), stroke: (paint: rgb("#b65a00"), thickness: 2pt, dash: "dotted"))
      // element seg_15
      line((-1.176, -1.618), (0, 2), stroke: (paint: rgb("#b65a00"), thickness: 2pt, dash: "dotted"))
      // element pt_1
      circle((0, 2), radius: 0.059, fill: rgb("#000000"), stroke: none)
      // element pt_2
      circle((1.902, 0.618), radius: 0.059, fill: rgb("#000000"), stroke: none)
      // element pt_3
      circle((1.176, -1.618), radius: 0.059, fill: rgb("#000000"), stroke: none)
      // element pt_4
      circle((-1.176, -1.618), radius: 0.059, fill: rgb("#000000"), stroke: none)
      // element pt_5
      circle((-1.902, 0.618), radius: 0.059, fill: rgb("#000000"), stroke: none)
    }))))
  })
  ]
  
  *No blue triangle.* The two blue neighbours of a point are the two points placed just before and just after it on the pentagon. These two points are not neighbours: they are joined in orange. So two blue lines starting from the same point never complete to a blue triangle.
  
  *No orange triangle.* A point is joined in orange to the two points of the opposite side. These two points are neighbours: they are joined in blue. So two orange lines starting from the same point never complete to an orange triangle.
  
  *No triangle is uniform: the result is no longer true with five people.* So six is the smallest suitable number of people.]
  #ubu-item-bloc(numbering("1)", 3), w: "1)")[#ubu-item(numbering("a)", 1), w: "a)")[A triangle is a combination of $3$ points chosen from $6$: there are $binom(6, 3)=20$* triangles*.
  
  A uniform triangle contains *no* two-coloured angle. In a triangle that is not uniform, two sides have the same colour and the third has the other colour. The angle formed by the two sides of the same colour is not two-coloured; the two others are. So it contains *exactly *$2$ two-coloured angles.]
  #ubu-item(numbering("a)", 2), w: "a)")[To form a two-coloured angle at this point, we choose a blue line ($b$ choices), then an orange line ($5 - b$ choices). By the multiplication principle, there are $b ( 5 - b )$ of them. We calculate this number for all the values of $b$: it is $0$ for $b = 0$ and $b = 5$, $4$ for $b = 1$ and $b = 4$, $6$ for $b = 2$ and $b = 3$. *So it is always less than or equal to *$6$*.*]
  #ubu-item(numbering("a)", 3), w: "a)")[There are $6$ points, so *at most *$6 times 6=36$* two-coloured angles*. Each two-coloured angle belongs to only one triangle, formed by the ends of its two lines. Each triangle that is not uniform contains $2$ of them. So the number of these triangles is *at most *$display(frac(36, 2))=18$.
  
  But there are $20$ triangles, and $20 - 18 = 2$. *There are always at least two uniform triangles.*]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 4), w: "a)", tete: [There are $binom(6, 2)=15$ lines, and $2$ possible colours for each: $2^(15)=32 thin 768$* colourings*.])[#ubu-code(```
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
          z = lien[j, k]
          if x == y and y == z:
              unis = unis + 1
      if unis < minimum:
          minimum = unis
  print(minimum)
  ```)
  
  The program displays $2$. It confirms question 3) c), and it also shows that we cannot do better: some colourings have exactly two uniform triangles.]]
  #ubu-item-bloc(numbering("1)", 4), w: "1)")[#ubu-item(numbering("a)", 1), w: "a)")[A is joined to $9$ people. If A had at most $3$ friends and at most $5$ strangers, there would be at most $8$ people. This is impossible: *A has at least *$4$* friends or at least *$6$* strangers*.]
  #ubu-item(numbering("a)", 2), w: "a)")[If two of these four people are friends, they form with A *three people who are all friends with one another*. Otherwise, these four people are all strangers to one another: they are *four people who are all strangers to one another*.]
  #ubu-item(numbering("a)", 3), w: "a)")[By question 1), among these six people, there are three who are all friends with one another or three who are all strangers to one another. In the first case, we have finished. In the second, we add A, who is a stranger to these three people: we obtain *four people who are all strangers to one another*.
  
  *In every case, the result is proved for ten people.*]]
  #ubu-item-bloc(numbering("1)", 5), w: "1)")[#ubu-item(numbering("a)", 1), w: "a)")[A is joined to $16$ people. If each of the three colours appeared at most $5$ times, there would be at most $3 times 5=15$ lines. *So one colour appears at least *$6$* times.*]
  #ubu-item(numbering("a)", 2), w: "a)")[Suppose that this colour is blue; the reasoning is the same for the two others. We look at the lines that join to one another six people joined to A in blue.
  
  If one of these lines is blue, it forms a blue triangle with A. Otherwise, these lines have only two colours, orange and grey. We then have six points and two colours: by question 1), there is a uniform triangle.
  
  *Among seventeen people and with three kinds of links, there is always a uniform triangle.*]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item-bloc(numbering("1)", 6), w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", tete: [A line corresponds to a pair of people: there are $binom(10, 2)=45$ of them. The tosses are independent, so the probability that the $45$ lines are all blue is $display(frac(1, 2^(45)))$. It is the same for orange. These two events are mutually exclusive, so the probability that the group is uniform is:])[$ frac(1, 2^(45))+frac(1, 2^(45))=frac(2, 2^(45))=frac(1, 2^(44)) $]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 2), w: "a)", tete: [There are $binom(100, 10)$ groups of $10$ people. The probability that at least one of them is uniform is less than or equal to the sum of their probabilities, which are all equal to $display(frac(1, 2^(44)))$:])[$ frac(17 thin 310 thin 309 thin 456 thin 440, 2^(44)) approx 0.984 $
  
  *So this probability is less than *$0.99$*.*]
  #ubu-item(numbering("a)", 3), w: "a)")[The complementary event, "no group of $10$ people is uniform", therefore has a probability greater than $0.01$. This probability is not zero: at least one result of the tosses makes this event occur. *So there is a gathering of *$100$* people without *$10$* people who are all friends with one another and without *$10$* people who are all strangers to one another.*
  
  *And yet we have not found any example*: the proof guarantees that there is one, without showing it. This is what makes this method so original: chance is used to prove a result that is certain.]]
]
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
#[
// <polices-du-corrige>
#set text(font: "Shantell Sans", weight: "light")
#show math.equation: set text(font: "Chiphre Math")
// </polices-du-corrige>
#block(width: 100%, fill: rgb("#f0f0f0"), inset: 10pt, radius: 4pt, above: 0.5em)[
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
  #context block(width: 100%, sticky: ubu-colle())[
  We start from a single person and look at all the lines that start from there. Since there are only two colours, one of them comes up often, and this is enough to conclude.
  ]
  
  #ubu-item(numbering("1)", 1), w: "1)", tete: [Choose a person A. $5$ lines start from A, sorted into $2$ colours: by the pigeonhole principle, at least $3$ have the same colour. Suppose that they are blue and that they join A to X, Y and Z.])[#ubu-item([•], w: "•")[If one of the lines between X, Y and Z is blue, for example the one joining X and Y, then A, X and Y form a uniform group: these three people are all friends with one another.]
  #ubu-item([•], w: "•")[If none of these lines is blue, they are all orange: X, Y and Z form a uniform group of three people who are all strangers to one another.]
  #ubu-item([•], w: "•")[If the three lines starting from A are orange, the reasoning is the same with the two colours swapped. *So, among six people, there is always a uniform group of three people.*]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 2), w: "1)", tete: [We place the points at the vertices of a regular pentagon. We colour the $5$ sides blue and the $5$ diagonals orange.])[#import "@preview/cetz:0.3.0"
  
  #align(center)[
  #cetz.canvas({
    import cetz.draw: *
    scale(x: 1.3542, y: 1.3542)
    rect((-2.4, -2.1), (2.4, 2.4), stroke: none)
    content((-2.4, 2.4), anchor: "north-west", box(width: 6.5cm, height: 6.094cm, clip: true, place(top + left, dx: -1cm, dy: -1cm, cetz.canvas({
      import cetz.draw: *
      scale(x: 1.3542, y: 1.3542)
      rect((-3.138, -2.838), (3.138, 3.138), stroke: none)
      // element seg_6
      line((0, 2), (1.902, 0.618), stroke: rgb("#2563eb") + 2pt)
      // element seg_7
      line((1.902, 0.618), (1.176, -1.618), stroke: rgb("#2563eb") + 2pt)
      // element seg_8
      line((1.176, -1.618), (-1.176, -1.618), stroke: rgb("#2563eb") + 2pt)
      // element seg_9
      line((-1.176, -1.618), (-1.902, 0.618), stroke: rgb("#2563eb") + 2pt)
      // element seg_10
      line((-1.902, 0.618), (0, 2), stroke: rgb("#2563eb") + 2pt)
      // element seg_11
      line((0, 2), (1.176, -1.618), stroke: (paint: rgb("#b65a00"), thickness: 2pt, dash: "dotted"))
      // element seg_12
      line((1.176, -1.618), (-1.902, 0.618), stroke: (paint: rgb("#b65a00"), thickness: 2pt, dash: "dotted"))
      // element seg_13
      line((-1.902, 0.618), (1.902, 0.618), stroke: (paint: rgb("#b65a00"), thickness: 2pt, dash: "dotted"))
      // element seg_14
      line((1.902, 0.618), (-1.176, -1.618), stroke: (paint: rgb("#b65a00"), thickness: 2pt, dash: "dotted"))
      // element seg_15
      line((-1.176, -1.618), (0, 2), stroke: (paint: rgb("#b65a00"), thickness: 2pt, dash: "dotted"))
      // element pt_1
      circle((0, 2), radius: 0.059, fill: rgb("#000000"), stroke: none)
      // element pt_2
      circle((1.902, 0.618), radius: 0.059, fill: rgb("#000000"), stroke: none)
      // element pt_3
      circle((1.176, -1.618), radius: 0.059, fill: rgb("#000000"), stroke: none)
      // element pt_4
      circle((-1.176, -1.618), radius: 0.059, fill: rgb("#000000"), stroke: none)
      // element pt_5
      circle((-1.902, 0.618), radius: 0.059, fill: rgb("#000000"), stroke: none)
    }))))
  })
  ]
  
  The two points joined in blue to the same point are its two neighbours on the pentagon. They are not neighbours of each other, so they are joined in orange: there is no blue triangle.
  
  The two points joined in orange to the same point are the ends of the opposite side. They are neighbours, so they are joined in blue: there is no orange triangle.
  
  *No group of three people is uniform: five people are not enough.*]
  #ubu-item(numbering("1)", 3), w: "1)")[Choose a person A, joined to the $9$ others. If A had at most $3$ friends and at most $5$ strangers, there would be at most $8$ other people: this is impossible. So A has at least $4$ friends or at least $6$ strangers.
  
  *A has at least *$4$* friends.* We take four of them. If two of these people are friends, they form with A three people who are all friends with one another. Otherwise, they are four people who are all strangers to one another.
  
  *A has at least *$6$* strangers.* We take six of them. By question 1), among them there are three people who are all friends with one another, and we have finished, or three people who are all strangers to one another. In this last case, we add A, who is a stranger to these three people: we obtain four people who are all strangers to one another.
  
  *The result is proved in every case.*]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 4), w: "1)", tete: [*A given group.* The lines joining $10$ people correspond to the pairs of people: there are $binom(10, 2)=45$ of them. The tosses are independent, so these $45$ lines are all blue with probability $display(frac(1, 2^(45)))$, and all orange with the same probability. These two events are mutually exclusive. The probability that the group is uniform is therefore:])[$ frac(1, 2^(45))+frac(1, 2^(45))=frac(2, 2^(45))=frac(1, 2^(44)) $
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  *All the groups.* There are $binom(100, 10)$ groups of $10$ people. The probability that at least one of them is uniform is less than or equal to the sum of their probabilities:
  ]
  
  $ frac(17 thin 310 thin 309 thin 456 thin 440, 2^(44)) approx 0.984 $
  
  *Conclusion.* This probability is strictly less than $1$. The complementary event, "no group of $10$ people is uniform", therefore has a non-zero probability: at least one result of the tosses makes it occur. *The required gathering exists.*
  
  *And yet we have not found any example*: the proof guarantees that there is one, without showing it.]
]
]



