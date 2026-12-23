makeLesson("S183", {
  "scripts": [
    [
      0,
      [
        "flag"
      ],
      [
        "set",
        "Khóa",
        0
      ],
      [
        "set",
        "Lệch",
        0
      ],
      [
        "clear"
      ],
      [
        "up"
      ],
      [
        "go",
        0,
        0
      ],
      [
        "say",
        "Kéo tâm"
      ]
    ],
    [
      0,
      [
        "click"
      ],
      [
        "if",
        [
          "=",
          [
            "var",
            "Khóa"
          ],
          0
        ],
        [
          [
            "set",
            "Khóa",
            1
          ],
          [
            "width",
            4
          ],
          [
            "send",
            "Kéo"
          ]
        ]
      ]
    ],
    [
      0,
      [
        "receive",
        "Kéo"
      ],
      [
        "up"
      ],
      [
        "go",
        -60,
        0
      ],
      [
        "down"
      ],
      [
        "go",
        60,
        0
      ],
      [
        "up"
      ],
      [
        "set",
        "Phải",
        60
      ],
      [
        "set",
        "Trái",
        60
      ],
      [
        "go",
        0,
        -40
      ],
      [
        "down"
      ],
      [
        "go",
        0,
        80
      ],
      [
        "up"
      ],
      [
        "set",
        "Trên",
        80
      ],
      [
        "set",
        "Dưới",
        40
      ],
      [
        "set",
        "Ngang",
        [
          "-",
          [
            "var",
            "Phải"
          ],
          [
            "var",
            "Trái"
          ]
        ]
      ],
      [
        "set",
        "Dọc",
        [
          "-",
          [
            "var",
            "Trên"
          ],
          [
            "var",
            "Dưới"
          ]
        ]
      ],
      [
        "either",
        [
          "=",
          [
            "var",
            "Ngang"
          ],
          0
        ],
        [
          [
            "either",
            [
              ">",
              [
                "var",
                "Dọc"
              ],
              0
            ],
            [
              [
                "send",
                "Chéo"
              ]
            ],
            [
              [
                "say",
                "Thiếu chéo"
              ]
            ]
          ]
        ],
        [
          [
            "say",
            "Lệch ngang"
          ]
        ]
      ]
    ],
    [
      0,
      [
        "receive",
        "Chéo"
      ],
      [
        "up"
      ],
      [
        "go",
        -50,
        -30
      ],
      [
        "down"
      ],
      [
        "go",
        50,
        30
      ],
      [
        "up"
      ],
      [
        "go",
        -50,
        30
      ],
      [
        "down"
      ],
      [
        "go",
        50,
        -30
      ],
      [
        "up"
      ],
      [
        "set",
        "Lệch",
        2
      ],
      [
        "send",
        "Hiện"
      ]
    ],
    [
      1,
      [
        "receive",
        "Hiện"
      ],
      [
        "say",
        "Hai thanh"
      ]
    ],
    [
      2,
      [
        "flag"
      ],
      [
        "go",
        0,
        -80
      ]
    ],
    [
      3,
      [
        "flag"
      ],
      [
        "go",
        -150,
        90
      ]
    ],
    [
      3,
      [
        "receive",
        "Hiện"
      ],
      [
        "set",
        "Số",
        [
          "var",
          "Lệch"
        ]
      ]
    ]
  ],
  "vars": [
    "Khóa",
    "Phải",
    "Trái",
    "Trên",
    "Dưới",
    "Ngang",
    "Dọc",
    "Lệch",
    "Số"
  ],
  "lists": {},
  "hiddenVars": [
    "Khóa"
  ],
  "bugs": [
    {
      "path": [
        2,
        7
      ],
      "kind": "variable",
      "wrong": [
        "set",
        "Phải",
        50
      ]
    }
  ],
  "count": 1,
  "tests": {
    "x": 50,
    "y": -30,
    "Ngang": 0,
    "Dọc": 40,
    "Lệch": 2,
    "Số": 2,
    "lines": 4,
    "say": "Hai thanh",
    "Phải": 60,
    "Trái": 60
  },
  "hint": "Lệch một đầu ngang:Đổi Phải từ 60 thành 50.",
  "positions": [
    [
      0,
      0
    ],
    [
      120,
      40
    ],
    [
      0,
      -80
    ],
    [
      -150,
      90
    ]
  ],
  "upright": true,
  "sizes": [
    36,
    36,
    120,
    36
  ],
  "layers": [
    4,
    3,
    1,
    2
  ],
  "round": {
    "mode": "click",
    "target": 0,
    "taps": 2,
    "guide": "Bấm Bút vẽ tại tâm. Hai đầu ngang cách tâm 60. Đầu trên cách 80 còn đầu dưới cách 40. Khi ngang cân và dọc lệch, vẽ đủ hai thanh chéo.",
    "call": "Diều hiện cả hai thanh chéo",
    "alt": 4
  },
  "printBreak": {
    "2": 8,
    "3": 6
  },
  "dense": true,
  "pen": true
});
