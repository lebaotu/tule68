makeLesson("S269", {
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
        "Vị",
        -40
      ],
      [
        "set",
        "Bên",
        0
      ],
      [
        "go",
        -40,
        10
      ],
      [
        "say",
        "Chạm điểm"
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
            "Xét"
          ]
        ]
      ]
    ],
    [
      0,
      [
        "receive",
        "Xét"
      ],
      [
        "either",
        [
          "<",
          [
            "var",
            "Vị"
          ],
          0
        ],
        [
          [
            "set",
            "Bên",
            1
          ],
          [
            "go",
            -120,
            10
          ],
          [
            "say",
            "Trái"
          ]
        ],
        [
          [
            "either",
            [
              ">",
              [
                "var",
                "Vị"
              ],
              0
            ],
            [
              [
                "set",
                "Bên",
                2
              ],
              [
                "go",
                80,
                10
              ],
              [
                "say",
                "Phải"
              ]
            ],
            [
              [
                "set",
                "Bên",
                0
              ],
              [
                "go",
                0,
                10
              ],
              [
                "say",
                "Trên"
              ]
            ]
          ]
        ]
      ]
    ],
    [
      1,
      [
        "receive",
        "Xét"
      ],
      [
        "wear",
        "Hai"
      ]
    ],
    [
      2,
      [
        "flag"
      ]
    ]
  ],
  "vars": [
    "Khóa",
    "Vị",
    "Bên"
  ],
  "lists": {},
  "hiddenVars": [
    "Khóa"
  ],
  "bugs": [
    {
      "path": [
        0,
        3
      ],
      "kind": "variable",
      "wrong": [
        "set",
        "Vị",
        0
      ]
    }
  ],
  "count": 1,
  "tests": {
    "Khóa": 1,
    "Vị": -40,
    "Bên": 1,
    "say": "Trái",
    "x": -120,
    "y": 10,
    "startX": -40
  },
  "hint": "Đặt điểm lên vạch:Đổi điểm từ âm 40 thành 0.",
  "positions": [
    [
      -40,
      10
    ],
    [
      100,
      30
    ],
    [
      0,
      70
    ]
  ],
  "upright": true,
  "sizes": [
    36,
    36,
    50
  ],
  "layers": [
    3,
    2,
    1
  ],
  "round": {
    "mode": "click",
    "target": 0,
    "taps": 2,
    "guide": "Bấm Cáo. Điểm nhỏ hơn 0 là bên trái, lớn hơn 0 là bên phải. Điểm bằng 0 nằm trên vạch.",
    "call": "Cáo đọc trái, phải hoặc trên vạch",
    "alt": 4
  }
});
