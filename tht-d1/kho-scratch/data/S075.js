makeLesson("S075", {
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
        "Bán",
        24
      ],
      [
        "set",
        "Thấy",
        0
      ],
      [
        "wipe",
        "Mảng"
      ],
      [
        "push",
        -20,
        "Mảng"
      ],
      [
        "push",
        40,
        "Mảng"
      ],
      [
        "push",
        40,
        "Mảng"
      ],
      [
        "push",
        -20,
        "Mảng"
      ],
      [
        "push",
        90,
        "Mảng"
      ],
      [
        "push",
        10,
        "Mảng"
      ],
      [
        "go",
        -80,
        40
      ],
      [
        "say",
        "Di đèn"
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
            "Soi"
          ]
        ]
      ]
    ],
    [
      0,
      [
        "receive",
        "Soi"
      ],
      [
        "go",
        30,
        -10
      ],
      [
        "set",
        "i",
        1
      ],
      [
        "repeat",
        3,
        [
          [
            "set",
            "Ôx",
            [
              "item",
              [
                "var",
                "i"
              ],
              "Mảng"
            ]
          ],
          [
            "add",
            "i",
            1
          ],
          [
            "set",
            "Ôy",
            [
              "item",
              [
                "var",
                "i"
              ],
              "Mảng"
            ]
          ],
          [
            "add",
            "i",
            1
          ],
          [
            "set",
            "Lệch",
            [
              "math",
              "abs",
              [
                "-",
                [
                  "pos"
                ],
                [
                  "var",
                  "Ôx"
                ]
              ]
            ]
          ],
          [
            "either",
            [
              "<",
              [
                "var",
                "Lệch"
              ],
              [
                "var",
                "Bán"
              ]
            ],
            [
              [
                "add",
                "Thấy",
                1
              ],
              [
                "set",
                "Chỗ",
                [
                  "var",
                  "Ôx"
                ]
              ],
              [
                "set",
                "Cao",
                [
                  "var",
                  "Ôy"
                ]
              ]
            ],
            [
              [
                "set",
                "Lệch",
                [
                  "var",
                  "Lệch"
                ]
              ]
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
            "Thấy"
          ],
          0
        ],
        [
          [
            "send",
            "Hiện"
          ],
          [
            "say",
            "Hiện"
          ]
        ],
        [
          [
            "say",
            "Tối"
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
        "go",
        [
          "var",
          "Chỗ"
        ],
        [
          "var",
          "Cao"
        ]
      ]
    ]
  ],
  "vars": [
    "Khóa",
    "Bán",
    "Thấy",
    "Chỗ",
    "Cao",
    "i",
    "Ôx",
    "Ôy",
    "Lệch"
  ],
  "lists": {
    "Mảng": []
  },
  "hiddenVars": [
    "Khóa",
    "i",
    "Ôx",
    "Ôy",
    "Lệch",
    "Cao"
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
        "Bán",
        8
      ]
    }
  ],
  "count": 1,
  "tests": {
    "Khóa": 1,
    "Bán": 24,
    "Thấy": 1,
    "Chỗ": 40,
    "Cao": -20,
    "say": "Hiện",
    "x": 30,
    "y": -10,
    "startX": -80,
    "other": 40,
    "otherY": -20
  },
  "hint": "Đèn quá hẹp:Đổi bán kính đèn từ 24 thành 8.",
  "positions": [
    [
      -80,
      40
    ],
    [
      120,
      40
    ],
    [
      0,
      80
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
    "guide": "Bấm Đèn. Đèn soi tới ô chữ. Chỉ mảng tranh nằm trong bán kính đèn mới hiện, rồi Cú đến đúng ô đó.",
    "call": "Tìm thấy chữ ẩn trong đêm",
    "alt": 4
  }
});
