makeLesson("S175", {
  "scripts": [
    [
      0,
      [
        "receive",
        "Mở"
      ],
      [
        "set",
        "Nét",
        0
      ],
      [
        "set",
        "Xoay",
        0
      ],
      [
        "down"
      ],
      [
        "move",
        50
      ],
      [
        "up"
      ],
      [
        "move",
        -50
      ],
      [
        "add",
        "Nét",
        1
      ],
      [
        "repeat",
        3,
        [
          [
            "turn",
            [
              "var",
              "Góc"
            ]
          ],
          [
            "add",
            "Xoay",
            [
              "var",
              "Góc"
            ]
          ],
          [
            "down"
          ],
          [
            "move",
            50
          ],
          [
            "up"
          ],
          [
            "move",
            -50
          ],
          [
            "add",
            "Nét",
            1
          ]
        ]
      ],
      [
        "either",
        [
          ">",
          [
            "var",
            "Xoay"
          ],
          30
        ],
        [
          [
            "send",
            "Hiện"
          ],
          [
            "say",
            "Mở cánh"
          ]
        ],
        [
          [
            "say",
            "Khép mép"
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
        "Góc",
        20
      ],
      [
        "set",
        "Xoay",
        0
      ],
      [
        "set",
        "Nét",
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
        0,
        10
      ],
      [
        "say",
        "Chạm cánh"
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
            "Mở"
          ]
        ]
      ]
    ],
    [
      1,
      [
        "receive",
        "Hiện"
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
      ],
      [
        "go",
        0,
        90
      ]
    ]
  ],
  "vars": [
    "Khóa",
    "Góc",
    "Xoay",
    "Nét"
  ],
  "lists": {},
  "hiddenVars": [
    "Khóa"
  ],
  "bugs": [
    {
      "path": [
        1,
        3
      ],
      "kind": "variable",
      "wrong": [
        "set",
        "Góc",
        0
      ]
    }
  ],
  "count": 1,
  "tests": {
    "Khóa": 1,
    "Góc": 20,
    "Xoay": 60,
    "Nét": 4,
    "x": 0,
    "y": 10,
    "startX": 0,
    "lines": 4,
    "say": "Mở cánh",
    "dir": 150
  },
  "hint": "Bỏ góc xoay:Đổi góc xoay từ 20 thành 0.",
  "positions": [
    [
      0,
      10
    ],
    [
      120,
      40
    ],
    [
      0,
      90
    ]
  ],
  "upright": true,
  "sizes": [
    36,
    36,
    60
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
    "guide": "Bấm Bút vẽ. In mép cánh, rồi xoay thêm 20 độ và in lại. Ba lần xoay cho thấy độ mở của cánh.",
    "call": "Hình cho thấy độ mở của cánh",
    "alt": 4
  },
  "pen": true
});
