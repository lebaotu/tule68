makeLesson("S481", {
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
        "Cần",
        2
      ],
      [
        "set",
        "Dài",
        0
      ],
      [
        "set",
        "Giờ",
        0
      ],
      [
        "wipe",
        "Dãy"
      ],
      [
        "wipe",
        "Bạn"
      ],
      [
        "push",
        1,
        "Dãy"
      ],
      [
        "push",
        0,
        "Dãy"
      ],
      [
        "push",
        1,
        "Dãy"
      ],
      [
        "push",
        1,
        "Dãy"
      ],
      [
        "push",
        1,
        "Bạn"
      ],
      [
        "push",
        0,
        "Bạn"
      ],
      [
        "push",
        1,
        "Bạn"
      ],
      [
        "push",
        1,
        "Bạn"
      ],
      [
        "say",
        "Tô lịch"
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
            "Giao"
          ]
        ]
      ]
    ],
    [
      0,
      [
        "receive",
        "Giao"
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
              "+",
              [
                "item",
                [
                  "var",
                  "i"
                ],
                "Dãy"
              ],
              [
                "item",
                [
                  "var",
                  "i"
                ],
                "Bạn"
              ]
            ]
          ],
          [
            "either",
            [
              "=",
              [
                "var",
                "Ô"
              ],
              2
            ],
            [
              [
                "add",
                "Dài",
                1
              ],
              [
                "if",
                [
                  "=",
                  [
                    "var",
                    "Dài"
                  ],
                  [
                    "var",
                    "Cần"
                  ]
                ],
                [
                  [
                    "set",
                    "Giờ",
                    [
                      "+",
                      [
                        "-",
                        [
                          "var",
                          "i"
                        ],
                        [
                          "var",
                          "Cần"
                        ]
                      ],
                      1
                    ]
                  ]
                ]
              ]
            ],
            [
              [
                "set",
                "Dài",
                0
              ]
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
        "either",
        [
          ">",
          [
            "var",
            "Giờ"
          ],
          0
        ],
        [
          [
            "say",
            [
              "join",
              "Giờ ",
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
            "Không gặp"
          ]
        ]
      ]
    ],
    [
      1,
      [
        "flag"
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
    "Cần",
    "Dài",
    "Giờ",
    "i",
    "Ô"
  ],
  "lists": {
    "Dãy": [],
    "Bạn": []
  },
  "hiddenVars": [
    "Khóa",
    "i",
    "Ô"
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
        "Cần",
        3
      ]
    }
  ],
  "count": 1,
  "tests": {
    "Cần": 2,
    "Dài": 2,
    "Giờ": 3,
    "Khóa": 1,
    "list": "1,0,1,1",
    "say": "Giờ 3",
    "x": -40,
    "startX": -40
  },
  "hint": "Cần ba ô:Đổi độ dài cần từ 2 thành 3.",
  "positions": [
    [
      -40,
      0
    ],
    [
      100,
      50
    ],
    [
      20,
      -40
    ]
  ],
  "upright": true,
  "sizes": [
    36,
    36,
    45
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
    "guide": "Bấm Bạn nhỏ. Ô chỉ được giữ khi cả hai lịch cùng rảnh. Báo giờ bắt đầu của đoạn rảnh liền nhau đủ độ dài cần.",
    "call": "Báo giờ chung sớm nhất đủ dài",
    "alt": 4
  }
});
