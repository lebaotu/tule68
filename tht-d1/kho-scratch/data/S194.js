makeLesson("S194", {
  "scripts": [
    [
      0,
      [
        "receive",
        "Nở"
      ],
      [
        "set",
        "R",
        56
      ],
      [
        "set",
        "Nét",
        0
      ],
      [
        "set",
        "Vòng",
        0
      ],
      [
        "set",
        "Lệch",
        0
      ],
      [
        "width",
        3
      ],
      [
        "repeat",
        [
          "var",
          "Tầng"
        ],
        [
          [
            "set",
            "R",
            [
              "-",
              [
                "var",
                "R"
              ],
              14
            ]
          ],
          [
            "set",
            "Nửa",
            [
              "/",
              [
                "var",
                "Góc"
              ],
              2
            ]
          ],
          [
            "turn",
            [
              "var",
              "Nửa"
            ]
          ],
          [
            "add",
            "Lệch",
            [
              "var",
              "Nửa"
            ]
          ],
          [
            "set",
            "k",
            0
          ],
          [
            "repeat",
            [
              "var",
              "Cánh"
            ],
            [
              [
                "up"
              ],
              [
                "go",
                0,
                0
              ],
              [
                "down"
              ],
              [
                "move",
                [
                  "var",
                  "R"
                ]
              ],
              [
                "up"
              ],
              [
                "move",
                [
                  "-",
                  0,
                  [
                    "var",
                    "R"
                  ]
                ]
              ],
              [
                "turn",
                [
                  "var",
                  "Góc"
                ]
              ],
              [
                "add",
                "Nét",
                1
              ],
              [
                "add",
                "k",
                1
              ]
            ]
          ],
          [
            "add",
            "Vòng",
            1
          ],
          [
            "push",
            [
              "var",
              "R"
            ],
            "Dãy"
          ]
        ]
      ],
      [
        "go",
        0,
        0
      ],
      [
        "send",
        "Hoa"
      ],
      [
        "either",
        [
          ">",
          [
            "var",
            "Lệch"
          ],
          1
        ],
        [
          [
            "say",
            "Lệch tầng"
          ]
        ],
        [
          [
            "say",
            "Che khuất"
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
        "Tầng",
        3
      ],
      [
        "set",
        "Cánh",
        5
      ],
      [
        "set",
        "Góc",
        72
      ],
      [
        "set",
        "Lệch",
        0
      ],
      [
        "set",
        "Nét",
        0
      ],
      [
        "set",
        "Vòng",
        0
      ],
      [
        "wipe",
        "Dãy"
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
        0
      ],
      [
        "say",
        "Chọn tầng"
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
            "Nở"
          ]
        ]
      ]
    ],
    [
      1,
      [
        "receive",
        "Hoa"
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
        "Hoa"
      ],
      [
        "if",
        [
          ">",
          [
            "var",
            "Vòng"
          ],
          0
        ],
        [
          [
            "wear",
            "Hai"
          ]
        ]
      ]
    ],
    [
      3,
      [
        "receive",
        "Hoa"
      ],
      [
        "set",
        "Biển",
        [
          "var",
          "Nét"
        ]
      ]
    ],
    [
      4,
      [
        "receive",
        "Hoa"
      ],
      [
        "set",
        "Giờ",
        [
          "var",
          "Lệch"
        ]
      ]
    ]
  ],
  "vars": [
    "Khóa",
    "Tầng",
    "Cánh",
    "R",
    "Góc",
    "Nửa",
    "Lệch",
    "Vòng",
    "Nét",
    "k",
    "Biển",
    "Giờ"
  ],
  "lists": {
    "Dãy": []
  },
  "hiddenVars": [
    "Khóa",
    "k",
    "R",
    "Nửa",
    "Cánh",
    "Góc"
  ],
  "bugs": [
    {
      "path": [
        1,
        5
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
    "Tầng": 3,
    "Cánh": 5,
    "Góc": 72,
    "R": 14,
    "Lệch": 108,
    "Vòng": 3,
    "Nét": 15,
    "Biển": 15,
    "Giờ": 108,
    "list": "42,28,14",
    "lines": 15,
    "say": "Lệch tầng",
    "x": 0,
    "y": 0,
    "startX": 0,
    "dir": -162
  },
  "hint": "Bỏ lệch tầng:Đổi góc cánh từ 72 thành 0.",
  "positions": [
    [
      0,
      0
    ],
    [
      130,
      40
    ],
    [
      -50,
      -46
    ],
    [
      -150,
      90
    ],
    [
      150,
      90
    ]
  ],
  "upright": true,
  "sizes": [
    36,
    36,
    52,
    36,
    36
  ],
  "layers": [
    5,
    4,
    1,
    2,
    3
  ],
  "round": {
    "mode": "click",
    "target": 0,
    "taps": 2,
    "guide": "Bấm Bút vẽ. Chọn 3 tầng, mỗi tầng 5 cánh. Tầng sau giảm bán kính 14 và xoay lệch nửa góc cánh để không cánh nào che hết tầng trong.",
    "call": "Không cánh nào che hết tầng trong",
    "alt": 4
  },
  "pen": true
});
