makeLesson("S275", {
  "scripts": [
    [
      0,
      [
        "receive",
        "Rót"
      ],
      [
        "set",
        "Mực",
        0
      ],
      [
        "set",
        "Giọt",
        0
      ],
      [
        "repeat",
        7,
        [
          [
            "add",
            "Mực",
            1
          ],
          [
            "add",
            "Giọt",
            1
          ]
        ]
      ],
      [
        "either",
        [
          "<",
          [
            "var",
            "Mực"
          ],
          [
            "var",
            "Đáy"
          ]
        ],
        [
          [
            "say",
            "Non"
          ]
        ],
        [
          [
            "either",
            [
              ">",
              [
                "var",
                "Mực"
              ],
              [
                "var",
                "Miệng"
              ]
            ],
            [
              [
                "say",
                "Tràn"
              ]
            ],
            [
              [
                "send",
                "Vừa"
              ],
              [
                "say",
                "Vừa"
              ]
            ]
          ]
        ]
      ]
    ],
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
        "Đáy",
        5
      ],
      [
        "set",
        "Miệng",
        9
      ],
      [
        "set",
        "Mực",
        0
      ],
      [
        "set",
        "Giọt",
        0
      ],
      [
        "go",
        -50,
        0
      ],
      [
        "say",
        "Giữ rót"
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
            "send",
            "Rót"
          ]
        ]
      ]
    ],
    [
      1,
      [
        "receive",
        "Vừa"
      ],
      [
        "wear",
        "Hai"
      ]
    ],
    [
      2,
      [
        "receive",
        "Vừa"
      ],
      [
        "wear",
        "Hai"
      ]
    ]
  ],
  "vars": [
    "Khóa",
    "Mực",
    "Đáy",
    "Miệng",
    "Giọt"
  ],
  "lists": {},
  "hiddenVars": [
    "Khóa"
  ],
  "bugs": [
    {
      "path": [
        0,
        4
      ],
      "kind": "variable",
      "wrong": [
        "repeat",
        4,
        [
          [
            "add",
            "Mực",
            1
          ],
          [
            "add",
            "Giọt",
            1
          ]
        ]
      ]
    }
  ],
  "count": 1,
  "tests": {
    "Khóa": 1,
    "Mực": 7,
    "Đáy": 5,
    "Miệng": 9,
    "Giọt": 7,
    "say": "Vừa",
    "x": -50,
    "startX": -50
  },
  "hint": "Rót thiếu giọt:Đổi số giọt từ 7 thành 4.",
  "positions": [
    [
      -50,
      0
    ],
    [
      90,
      24
    ],
    [
      16,
      -24
    ],
    [
      -130,
      40
    ]
  ],
  "upright": true,
  "sizes": [
    36,
    36,
    50,
    36
  ],
  "layers": [
    4,
    3,
    2,
    1
  ],
  "round": {
    "mode": "click",
    "target": 0,
    "taps": 2,
    "guide": "Bấm Ếch. Rót 7 giọt. Dưới vạch 5 là non, trên vạch 9 là tràn, khoảng giữa là vừa đủ.",
    "call": "Báo non, vừa đủ hay tràn vạch",
    "alt": 4
  }
});
