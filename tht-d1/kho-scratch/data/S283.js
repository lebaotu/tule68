makeLesson("S283", {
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
        "Khô",
        30
      ],
      [
        "set",
        "Ướt",
        70
      ],
      [
        "set",
        "Héo",
        0
      ],
      [
        "set",
        "Xanh",
        0
      ],
      [
        "set",
        "Mưa",
        0
      ],
      [
        "wipe",
        "Dãy"
      ],
      [
        "push",
        20,
        "Dãy"
      ],
      [
        "push",
        80,
        "Dãy"
      ],
      [
        "push",
        50,
        "Dãy"
      ],
      [
        "push",
        10,
        "Dãy"
      ],
      [
        "push",
        45,
        "Dãy"
      ],
      [
        "wear",
        "Một"
      ],
      [
        "say",
        "Chỉnh độ ẩm"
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
            "Tưới"
          ]
        ]
      ]
    ],
    [
      0,
      [
        "receive",
        "Tưới"
      ],
      [
        "set",
        "i",
        1
      ],
      [
        "repeat",
        5,
        [
          [
            "set",
            "Ẩm",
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
            "either",
            [
              "<",
              [
                "var",
                "Ẩm"
              ],
              [
                "var",
                "Khô"
              ]
            ],
            [
              [
                "wear",
                "Ba"
              ],
              [
                "add",
                "Héo",
                1
              ]
            ],
            [
              [
                "either",
                [
                  ">",
                  [
                    "var",
                    "Ẩm"
                  ],
                  [
                    "var",
                    "Ướt"
                  ]
                ],
                [
                  [
                    "wear",
                    "Hai"
                  ],
                  [
                    "add",
                    "Mưa",
                    1
                  ]
                ],
                [
                  [
                    "wear",
                    "Một"
                  ],
                  [
                    "add",
                    "Xanh",
                    1
                  ]
                ]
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
          "=",
          [
            "var",
            "Xanh"
          ],
          2
        ],
        [
          [
            "send",
            "Xanh"
          ]
        ],
        [
          [
            "say",
            "Chưa lại"
          ]
        ]
      ]
    ],
    [
      1,
      [
        "receive",
        "Xanh"
      ],
      [
        "say",
        [
          "join",
          "Héo ",
          [
            "var",
            "Héo"
          ]
        ]
      ]
    ],
    [
      2,
      [
        "receive",
        "Xanh"
      ],
      [
        "set",
        "Số",
        [
          "var",
          "Héo"
        ]
      ]
    ],
    [
      3,
      [
        "receive",
        "Xanh"
      ],
      [
        "wear",
        "Hai"
      ]
    ]
  ],
  "vars": [
    "Khóa",
    "Khô",
    "Ướt",
    "Héo",
    "Xanh",
    "Mưa",
    "Ẩm",
    "i",
    "Số"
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
        3
      ],
      "kind": "variable",
      "wrong": [
        "set",
        "Khô",
        60
      ]
    }
  ],
  "count": 1,
  "tests": {
    "Khô": 30,
    "Ướt": 70,
    "Héo": 2,
    "Xanh": 2,
    "Mưa": 1,
    "Ẩm": 45,
    "Số": 2,
    "wear": 1,
    "Khóa": 1,
    "say": "Héo 2",
    "list": "20,80,50,10,45"
  },
  "hint": "Khô từ 60:Đổi Khô từ 30 thành 60.",
  "positions": [
    [
      -20,
      -10
    ],
    [
      120,
      40
    ],
    [
      -150,
      80
    ],
    [
      40,
      50
    ]
  ],
  "upright": true,
  "sizes": [
    36,
    36,
    36,
    55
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
    "guide": "Bấm Mầm cây. Dưới 30 là héo, trên 70 là quá ướt, khoảng giữa trở lại xanh. Đếm số lần héo rồi đọc khi đã xanh lại đúng hai lần.",
    "call": "Báo số lần lá héo",
    "alt": 4
  },
  "printBreak": {
    "2": 3
  }
});
