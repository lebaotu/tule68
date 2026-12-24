makeLesson("S387", {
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
        "Mở",
        1
      ],
      [
        "set",
        "Ngọc",
        0
      ],
      [
        "set",
        "Giờ",
        0
      ],
      [
        "set",
        "Điểm",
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
        1,
        "Dãy"
      ],
      [
        "push",
        2,
        "Dãy"
      ],
      [
        "push",
        2,
        "Dãy"
      ],
      [
        "say",
        "Chọn nhánh"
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
            "Hang"
          ]
        ]
      ]
    ],
    [
      0,
      [
        "receive",
        "Hang"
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
            "Nhánh",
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
              "=",
              [
                "var",
                "Nhánh"
              ],
              1
            ],
            [
              [
                "add",
                "Ngọc",
                1
              ],
              [
                "set",
                "Mở",
                0
              ]
            ],
            [
              [
                "if",
                [
                  "=",
                  [
                    "var",
                    "Mở"
                  ],
                  1
                ],
                [
                  [
                    "add",
                    "Giờ",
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
        "set",
        "Điểm",
        [
          "+",
          [
            "×",
            [
              "var",
              "Giờ"
            ],
            3
          ],
          [
            "var",
            "Ngọc"
          ]
        ]
      ],
      [
        "send",
        "Chốt"
      ]
    ],
    [
      1,
      [
        "receive",
        "Chốt"
      ],
      [
        "go",
        [
          "-",
          40,
          [
            "×",
            [
              "var",
              "Mở"
            ],
            80
          ]
        ],
        40
      ]
    ],
    [
      2,
      [
        "flag"
      ]
    ],
    [
      3,
      [
        "receive",
        "Chốt"
      ],
      [
        "set",
        "Số",
        [
          "var",
          "Điểm"
        ]
      ],
      [
        "say",
        [
          "join",
          "Điểm ",
          [
            "var",
            "Điểm"
          ]
        ]
      ]
    ]
  ],
  "vars": [
    "Khóa",
    "Mở",
    "Ngọc",
    "Giờ",
    "Điểm",
    "i",
    "Nhánh",
    "Số"
  ],
  "lists": {
    "Dãy": []
  },
  "hiddenVars": [
    "Khóa",
    "i",
    "Nhánh"
  ],
  "bugs": [
    {
      "path": [
        2,
        3,
        2,
        1,
        2,
        1
      ],
      "kind": "variable",
      "wrong": [
        "set",
        "Mở",
        1
      ]
    }
  ],
  "count": 1,
  "tests": {
    "Mở": 0,
    "Ngọc": 1,
    "Giờ": 1,
    "Điểm": 4,
    "Số": 4,
    "Khóa": 1,
    "list": "2,1,2,2",
    "say": "Điểm 4",
    "x": -40,
    "startX": -40,
    "other": 40
  },
  "hint": "Cửa không đóng:Đổi đặt Mở thành 0 sang thành 1.",
  "positions": [
    [
      -40,
      10
    ],
    [
      -120,
      40
    ],
    [
      100,
      20
    ],
    [
      140,
      80
    ]
  ],
  "upright": true,
  "sizes": [
    36,
    90,
    36,
    36
  ],
  "layers": [
    4,
    1,
    3,
    2
  ],
  "round": {
    "mode": "click",
    "target": 0,
    "taps": 2,
    "guide": "Bấm Ếch. Nhánh 2 lấy thời gian khi cửa còn mở. Nhánh 1 lấy ngọc và đóng cửa thời gian. Cuối hang đổi mỗi giây dư thành ba điểm rồi cộng ngọc.",
    "call": "Cuối hang quy đổi thời gian dư thành điểm",
    "alt": 4
  }
});
