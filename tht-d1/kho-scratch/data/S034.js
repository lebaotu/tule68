makeLesson("S034", {
  "scripts": [
    [
      0,
      [
        "receive",
        "Vòng"
      ],
      [
        "set",
        "i",
        1
      ],
      [
        "repeat",
        4,
        [
          [
            "set",
            "Ô",
            [
              "item",
              [
                "var",
                "i"
              ],
              "Ngã"
            ]
          ],
          [
            "add",
            "i",
            1
          ],
          [
            "either",
            [
              "<",
              [
                "var",
                "Ô"
              ],
              [
                "var",
                "Cấm"
              ]
            ],
            [
              [
                "set",
                "Gần",
                [
                  "var",
                  "Ô"
                ]
              ],
              [
                "add",
                "Đi",
                1
              ]
            ],
            [
              [
                "add",
                "Vòng",
                1
              ]
            ]
          ]
        ]
      ],
      [
        "push",
        [
          "var",
          "Cấm"
        ],
        "Dãy"
      ],
      [
        "set",
        "Quãng",
        [
          "-",
          [
            "var",
            "Cấm"
          ],
          [
            "var",
            "Gần"
          ]
        ]
      ],
      [
        "set",
        "Bù",
        [
          "-",
          11,
          [
            "var",
            "Cấm"
          ]
        ]
      ],
      [
        "go",
        [
          "-",
          [
            "×",
            [
              "var",
              "Gần"
            ],
            20
          ],
          80
        ],
        -20
      ],
      [
        "send",
        "Đánh"
      ],
      [
        "say",
        [
          "join",
          "Lùi ",
          [
            "var",
            "Gần"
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
        "Cấm",
        7
      ],
      [
        "set",
        "Gần",
        0
      ],
      [
        "set",
        "Đi",
        0
      ],
      [
        "set",
        "Vòng",
        0
      ],
      [
        "set",
        "Quãng",
        0
      ],
      [
        "set",
        "Bù",
        0
      ],
      [
        "wipe",
        "Dãy"
      ],
      [
        "wipe",
        "Ngã"
      ],
      [
        "push",
        2,
        "Ngã"
      ],
      [
        "push",
        5,
        "Ngã"
      ],
      [
        "push",
        8,
        "Ngã"
      ],
      [
        "push",
        11,
        "Ngã"
      ],
      [
        "go",
        -80,
        -20
      ],
      [
        "say",
        "Chặn phố"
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
            "Vòng"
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
        40,
        40
      ]
    ],
    [
      2,
      [
        "receive",
        "Đánh"
      ],
      [
        "set",
        "Biển",
        [
          "var",
          "Gần"
        ]
      ]
    ],
    [
      3,
      [
        "flag"
      ],
      [
        "go",
        20,
        20
      ]
    ]
  ],
  "vars": [
    "Khóa",
    "Cấm",
    "Gần",
    "Đi",
    "Vòng",
    "Quãng",
    "Bù",
    "i",
    "Ô",
    "Biển"
  ],
  "lists": {
    "Dãy": [],
    "Ngã": []
  },
  "hiddenVars": [
    "Khóa",
    "i",
    "Ô"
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
        "Cấm",
        1
      ]
    }
  ],
  "count": 1,
  "tests": {
    "Khóa": 1,
    "Cấm": 7,
    "Gần": 5,
    "Đi": 2,
    "Vòng": 2,
    "Quãng": 2,
    "Bù": 4,
    "Biển": 5,
    "list": "7",
    "say": "Lùi 5",
    "x": 20,
    "startX": -80
  },
  "hint": "Chặn quá sớm:Đổi phố bị chặn từ 7 thành 1.",
  "positions": [
    [
      -80,
      -20
    ],
    [
      40,
      40
    ],
    [
      -140,
      60
    ],
    [
      20,
      20
    ]
  ],
  "upright": true,
  "sizes": [
    36,
    36,
    36,
    70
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
    "guide": "Bấm Xe nhỏ. Phố bị chặn thì xe lùi về ngã rẽ gần nhất còn mở, đánh dấu phố đó, rồi vòng qua các ngã phía sau.",
    "call": "Đánh dấu đoạn đường tránh",
    "alt": 4
  }
});
