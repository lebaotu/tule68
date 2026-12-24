makeLesson("S434", {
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
        "Ô",
        2
      ],
      [
        "set",
        "SốA",
        3
      ],
      [
        "set",
        "SốB",
        5
      ],
      [
        "set",
        "CaoA",
        0
      ],
      [
        "set",
        "CaoB",
        0
      ],
      [
        "go",
        -30,
        10
      ],
      [
        "say",
        "Kéo thẻ"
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
            "Dựng"
          ]
        ]
      ]
    ],
    [
      0,
      [
        "receive",
        "Dựng"
      ],
      [
        "set",
        "CaoA",
        0
      ],
      [
        "set",
        "CaoB",
        0
      ],
      [
        "set",
        "Chênh",
        0
      ],
      [
        "repeat",
        [
          "var",
          "SốA"
        ],
        [
          [
            "add",
            "CaoA",
            [
              "var",
              "Ô"
            ]
          ]
        ]
      ],
      [
        "repeat",
        [
          "var",
          "SốB"
        ],
        [
          [
            "add",
            "CaoB",
            [
              "var",
              "Ô"
            ]
          ]
        ]
      ],
      [
        "either",
        [
          ">",
          [
            "var",
            "CaoB"
          ],
          [
            "var",
            "CaoA"
          ]
        ],
        [
          [
            "set",
            "Chênh",
            [
              "-",
              [
                "var",
                "CaoB"
              ],
              [
                "var",
                "CaoA"
              ]
            ]
          ]
        ],
        [
          [
            "set",
            "Chênh",
            0
          ]
        ]
      ],
      [
        "set",
        "Kiểm",
        [
          "+",
          [
            "var",
            "Chênh"
          ],
          [
            "var",
            "CaoA"
          ]
        ]
      ],
      [
        "either",
        [
          "=",
          [
            "var",
            "Kiểm"
          ],
          [
            "var",
            "CaoB"
          ]
        ],
        [
          [
            "send",
            "Xong"
          ],
          [
            "say",
            [
              "join",
              "Chênh ",
              [
                "var",
                "Chênh"
              ]
            ]
          ]
        ],
        [
          [
            "say",
            "Lệch gốc"
          ]
        ]
      ]
    ],
    [
      2,
      [
        "receive",
        "Xong"
      ],
      [
        "set",
        "Biển",
        [
          "var",
          "Chênh"
        ]
      ]
    ],
    [
      3,
      [
        "receive",
        "Xong"
      ],
      [
        "set",
        "Giờ",
        [
          "var",
          "CaoB"
        ]
      ]
    ],
    [
      1,
      [
        "receive",
        "Xong"
      ],
      [
        "go",
        90,
        [
          "var",
          "Chênh"
        ]
      ]
    ]
  ],
  "vars": [
    "Khóa",
    "Ô",
    "SốA",
    "SốB",
    "CaoA",
    "CaoB",
    "Chênh",
    "Kiểm",
    "Biển",
    "Giờ"
  ],
  "lists": {},
  "hiddenVars": [
    "Khóa",
    "Kiểm"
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
        "Ô",
        1
      ]
    }
  ],
  "count": 1,
  "tests": {
    "Khóa": 1,
    "Ô": 2,
    "SốA": 3,
    "SốB": 5,
    "CaoA": 6,
    "CaoB": 10,
    "Chênh": 4,
    "Kiểm": 10,
    "Biển": 4,
    "Giờ": 10,
    "say": "Chênh 4",
    "x": -30,
    "startX": -30
  },
  "hint": "Hạ ô:Đổi số bạn mỗi ô từ 2 thành 1.",
  "positions": [
    [
      -30,
      10
    ],
    [
      90,
      20
    ],
    [
      -140,
      70
    ],
    [
      140,
      70
    ]
  ],
  "upright": true,
  "sizes": [
    36,
    36,
    36,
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
    "guide": "Bấm Bạn nhỏ. Mỗi ô là số bạn. Dựng hai cột từ cùng vạch gốc rồi đọc độ chênh.",
    "call": "Nhìn thấy độ chênh giữa hai cột",
    "alt": 4
  },
  "dense": true
});
