makeLesson("S174", {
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
        "Cao",
        120
      ],
      [
        "set",
        "Bậc",
        4
      ],
      [
        "set",
        "Đoạn",
        0
      ],
      [
        "clear"
      ],
      [
        "up"
      ],
      [
        "dir",
        90
      ],
      [
        "go",
        -40,
        -80
      ],
      [
        "say",
        "Chọn bậc"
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
            "Bậc"
          ]
        ]
      ]
    ],
    [
      0,
      [
        "receive",
        "Bậc"
      ],
      [
        "set",
        "Đoạn",
        [
          "/",
          [
            "var",
            "Cao"
          ],
          [
            "var",
            "Bậc"
          ]
        ]
      ],
      [
        "width",
        5
      ],
      [
        "down"
      ],
      [
        "repeat",
        [
          "var",
          "Bậc"
        ],
        [
          [
            "dir",
            0
          ],
          [
            "move",
            [
              "var",
              "Đoạn"
            ]
          ],
          [
            "dir",
            90
          ],
          [
            "move",
            16
          ]
        ]
      ],
      [
        "up"
      ],
      [
        "either",
        [
          "=",
          [
            "height"
          ],
          40
        ],
        [
          [
            "send",
            "Tới"
          ]
        ],
        [
          [
            "say",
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
        110,
        30
      ]
    ],
    [
      1,
      [
        "receive",
        "Tới"
      ],
      [
        "say",
        "Chạm ngưỡng"
      ]
    ],
    [
      2,
      [
        "flag"
      ],
      [
        "go",
        160,
        -120
      ]
    ]
  ],
  "vars": [
    "Khóa",
    "Cao",
    "Bậc",
    "Đoạn"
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
        "Cao",
        90
      ]
    }
  ],
  "count": 1,
  "tests": {
    "x": 24,
    "y": 40,
    "startX": -40,
    "Cao": 120,
    "Bậc": 4,
    "Đoạn": 30,
    "lines": 8,
    "say": "Chạm ngưỡng"
  },
  "hint": "Hạ chiều cao:Đổi Cao từ 120 thành 90.",
  "positions": [
    [
      -40,
      -80
    ],
    [
      110,
      30
    ],
    [
      160,
      -120
    ]
  ],
  "upright": true,
  "sizes": [
    36,
    36,
    32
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
    "guide": "Bấm Bút vẽ. Chia chiều cao 120 cho 4 bậc để mỗi đoạn đứng bằng nhau. Bậc cuối phải chạm ngưỡng y 40.",
    "call": "Bậc cuối chạm ngưỡng cửa",
    "alt": 4
  },
  "pen": true
});
