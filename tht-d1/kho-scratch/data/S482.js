makeLesson("S482", {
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
        "Chờ",
        6
      ],
      [
        "set",
        "Vòng",
        11
      ],
      [
        "set",
        "Đi",
        0
      ],
      [
        "wipe",
        "Dãy"
      ],
      [
        "push",
        2,
        "Dãy"
      ],
      [
        "push",
        3,
        "Dãy"
      ],
      [
        "push",
        4,
        "Dãy"
      ],
      [
        "go",
        -36,
        6
      ],
      [
        "say",
        "Chọn đường"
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
            "Đi"
          ]
        ]
      ]
    ],
    [
      0,
      [
        "receive",
        "Đi"
      ],
      [
        "set",
        "i",
        1
      ],
      [
        "set",
        "Đi",
        0
      ],
      [
        "repeat",
        [
          "length",
          "Dãy"
        ],
        [
          [
            "add",
            "Đi",
            [
              "item",
              [
                "var",
                "i"
              ],
              "Dãy"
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
        "ChờT",
        [
          "+",
          [
            "var",
            "Đi"
          ],
          [
            "var",
            "Chờ"
          ]
        ]
      ],
      [
        "either",
        [
          "<",
          [
            "var",
            "Vòng"
          ],
          [
            "var",
            "ChờT"
          ]
        ],
        [
          [
            "send",
            "Rẽ"
          ],
          [
            "say",
            [
              "join",
              "Vòng ",
              [
                "var",
                "Vòng"
              ]
            ]
          ]
        ],
        [
          [
            "say",
            [
              "join",
              "Chờ ",
              [
                "var",
                "ChờT"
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
        "Rẽ"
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
    "i",
    "Đi",
    "Chờ",
    "Vòng",
    "ChờT"
  ],
  "lists": {
    "Dãy": []
  },
  "hiddenVars": [
    "Khóa",
    "i"
  ],
  "bugs": [
    {
      "path": [
        0,
        4
      ],
      "kind": "variable",
      "wrong": [
        "set",
        "Vòng",
        16
      ]
    }
  ],
  "count": 1,
  "tests": {
    "Khóa": 1,
    "Chờ": 6,
    "Vòng": 11,
    "Đi": 9,
    "ChờT": 15,
    "i": 4,
    "list": "2,3,4",
    "say": "Vòng 11",
    "x": -36,
    "startX": -36
  },
  "hint": "Đường phụ dài hơn:Đổi đường phụ từ 11 thành 16.",
  "positions": [
    [
      -36,
      6
    ],
    [
      90,
      18
    ],
    [
      10,
      -36
    ]
  ],
  "upright": true,
  "sizes": [
    36,
    36,
    40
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
    "guide": "Bấm Xe nhỏ. Cộng thời gian từng đoạn rồi cộng thêm lúc chờ. Nếu đường phụ ngắn hơn thì đi vòng.",
    "call": "So thời gian chờ với thời gian đi vòng",
    "alt": 4
  }
});
