makeLesson("S328", {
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
        "Gió",
        10
      ],
      [
        "set",
        "Giỏ",
        20
      ],
      [
        "set",
        "Chỗ",
        -40
      ],
      [
        "set",
        "Bước",
        3
      ],
      [
        "set",
        "Hụt",
        0
      ],
      [
        "go",
        20,
        -30
      ],
      [
        "say",
        "Đặt giỏ"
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
            "Rơi"
          ]
        ]
      ]
    ],
    [
      0,
      [
        "receive",
        "Rơi"
      ],
      [
        "set",
        "i",
        1
      ],
      [
        "repeat",
        [
          "var",
          "Bước"
        ],
        [
          [
            "add",
            "Chỗ",
            [
              "var",
              "Gió"
            ]
          ],
          [
            "add",
            "i",
            1
          ]
        ]
      ],
      [
        "set",
        "Hụt",
        [
          "math",
          "abs",
          [
            "-",
            [
              "var",
              "Giỏ"
            ],
            [
              "var",
              "Chỗ"
            ]
          ]
        ]
      ],
      [
        "send",
        "Đến"
      ],
      [
        "either",
        [
          "=",
          [
            "var",
            "Hụt"
          ],
          0
        ],
        [
          [
            "say",
            "Đỡ được"
          ]
        ],
        [
          [
            "send",
            "Hụt"
          ]
        ]
      ]
    ],
    [
      1,
      [
        "flag"
      ],
      [
        "go",
        -40,
        60
      ]
    ],
    [
      1,
      [
        "receive",
        "Đến"
      ],
      [
        "go",
        [
          "var",
          "Chỗ"
        ],
        60
      ]
    ],
    [
      2,
      [
        "receive",
        "Hụt"
      ],
      [
        "say",
        [
          "join",
          "Hụt ",
          [
            "var",
            "Hụt"
          ]
        ]
      ]
    ]
  ],
  "vars": [
    "Khóa",
    "Gió",
    "Giỏ",
    "Chỗ",
    "Bước",
    "Hụt",
    "i"
  ],
  "lists": {},
  "hiddenVars": [
    "Khóa",
    "i"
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
        "Gió",
        20
      ]
    }
  ],
  "count": 1,
  "tests": {
    "Gió": 10,
    "Giỏ": 20,
    "Chỗ": -10,
    "Bước": 3,
    "Hụt": 30,
    "Khóa": 1,
    "say": "Hụt 30",
    "x": 20,
    "startX": 20,
    "other": -10
  },
  "hint": "Gió mạnh hơn:Đổi gió từ 10 thành 20.",
  "positions": [
    [
      20,
      -30
    ],
    [
      -40,
      60
    ],
    [
      110,
      30
    ]
  ],
  "upright": true,
  "sizes": [
    36,
    50,
    36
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
    "guide": "Bấm Giỏ sao. Quả trôi thêm một đoạn gió ở mỗi bước. Khoảng hụt là độ lệch giữa giỏ và chỗ quả dừng.",
    "call": "Vẽ khoảng hụt từ giỏ tới quả",
    "alt": 4
  }
});
