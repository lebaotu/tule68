makeLesson("S274", {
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
        "Cân",
        4
      ],
      [
        "set",
        "Tổng",
        0
      ],
      [
        "set",
        "Thiếu",
        0
      ],
      [
        "wipe",
        "Dãy"
      ],
      [
        "push",
        10,
        "Dãy"
      ],
      [
        "push",
        5,
        "Dãy"
      ],
      [
        "push",
        5,
        "Dãy"
      ],
      [
        "say",
        "Dán tem"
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
            "Dán"
          ]
        ]
      ]
    ],
    [
      0,
      [
        "receive",
        "Dán"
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
            "add",
            "Tổng",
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
        "Phí",
        [
          "×",
          [
            "var",
            "Cân"
          ],
          6
        ]
      ],
      [
        "either",
        [
          "<",
          [
            "var",
            "Tổng"
          ],
          [
            "var",
            "Phí"
          ]
        ],
        [
          [
            "set",
            "Thiếu",
            [
              "-",
              [
                "var",
                "Phí"
              ],
              [
                "var",
                "Tổng"
              ]
            ]
          ],
          [
            "send",
            "Thiếu"
          ]
        ],
        [
          [
            "say",
            "Đủ tem"
          ]
        ]
      ]
    ],
    [
      2,
      [
        "flag"
      ],
      [
        "wear",
        "Một"
      ]
    ],
    [
      2,
      [
        "receive",
        "Thiếu"
      ],
      [
        "wear",
        "Hai"
      ],
      [
        "say",
        [
          "join",
          "Thiếu ",
          [
            "var",
            "Thiếu"
          ]
        ]
      ]
    ],
    [
      1,
      [
        "receive",
        "Thiếu"
      ],
      [
        "set",
        "Số",
        [
          "var",
          "Thiếu"
        ]
      ]
    ]
  ],
  "vars": [
    "Khóa",
    "Cân",
    "Tổng",
    "Thiếu",
    "Phí",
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
        "Cân",
        6
      ]
    }
  ],
  "count": 1,
  "tests": {
    "Cân": 4,
    "Tổng": 20,
    "Phí": 24,
    "Thiếu": 4,
    "Số": 4,
    "Khóa": 1,
    "say": "Thiếu 4",
    "list": "10,5,5"
  },
  "hint": "Cân thành 6:Đổi Cân từ 4 thành 6.",
  "positions": [
    [
      -60,
      30
    ],
    [
      110,
      20
    ],
    [
      10,
      -20
    ],
    [
      -60,
      -70
    ]
  ],
  "upright": true,
  "sizes": [
    36,
    36,
    70,
    80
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
    "guide": "Bấm Bạn nhỏ để dán ba tem 10, 5 và 5. Phí bằng cân nặng nhân 6. Thư hiện số tiền còn thiếu nếu tổng tem chưa đủ phí.",
    "call": "Thư hiện số tiền tem còn thiếu",
    "alt": 4
  }
});
