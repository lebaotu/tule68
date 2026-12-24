makeLesson("S419", {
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
        "Giọt",
        5
      ],
      [
        "set",
        "Giờ",
        0
      ],
      [
        "go",
        -40,
        10
      ],
      [
        "say",
        "Chọn nắng"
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
            "Nắng"
          ]
        ]
      ]
    ],
    [
      0,
      [
        "receive",
        "Nắng"
      ],
      [
        "set",
        "Giờ",
        0
      ],
      [
        "set",
        "Còn",
        [
          "var",
          "Giọt"
        ]
      ],
      [
        "repeat",
        [
          "var",
          "Còn"
        ],
        [
          [
            "add",
            "Giờ",
            1
          ],
          [
            "add",
            "Giọt",
            -1
          ]
        ]
      ],
      [
        "either",
        [
          "=",
          [
            "var",
            "Giọt"
          ],
          0
        ],
        [
          [
            "send",
            "Hết"
          ],
          [
            "say",
            [
              "join",
              "Khô ",
              [
                "var",
                "Giờ"
              ]
            ]
          ]
        ],
        [
          [
            "say",
            [
              "join",
              "Còn ",
              [
                "var",
                "Giọt"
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
        "Hết"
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
    "Giọt",
    "Giờ",
    "Còn"
  ],
  "lists": {},
  "hiddenVars": [
    "Khóa"
  ],
  "bugs": [
    {
      "path": [
        2,
        4,
        2,
        1
      ],
      "kind": "variable",
      "wrong": [
        "add",
        "Giọt",
        0
      ]
    }
  ],
  "count": 1,
  "tests": {
    "Khóa": 1,
    "Giọt": 0,
    "Giờ": 5,
    "Còn": 5,
    "say": "Khô 5",
    "x": -40,
    "startX": -40
  },
  "hint": "Quên lấy giọt:Đổi giọt mỗi giờ từ âm 1 thành 0.",
  "positions": [
    [
      -40,
      10
    ],
    [
      80,
      20
    ],
    [
      10,
      -30
    ]
  ],
  "upright": true,
  "sizes": [
    40,
    36,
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
    "guide": "Bấm Mặt Trời. Mỗi giờ lấy đi một giọt. Khi hết giọt, đọc giờ lá khô hẳn.",
    "call": "Đọc giờ lá khô hẳn",
    "alt": 4
  }
});
